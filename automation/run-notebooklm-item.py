#!/usr/bin/env python3
"""Run one collect-resources-about-game item end to end.

Stages: claim -> import source -> isolate -> summary -> 3 artifacts -> export ->
upload -> publish ready -> deliver to the remote inbox -> write the run report.

Every stage is logged with its name. On failure the item is recorded through the
producer's `fail` with the failing stage, so a later reader can tell exactly where it
stopped instead of seeing a vague "failed".

Usage:
  run-notebooklm-item.py --resource-id youtube-XXXXXXXXXXX --state-dir <dir> [--item-dir <dir>]
"""
from __future__ import annotations

import argparse
import datetime as dt
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
import hashlib
from collections import Counter
from collections.abc import Mapping
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "automation"))
import artifact_storage  # noqa: E402
import notebooklm_producer as producer  # noqa: E402  (single source of truth for candidates)
BROWSER = ROOT / "automation" / "browser"
CATALOG = ROOT / "src" / "data" / "resources.json"
PRODUCER = ROOT / "scripts" / "notebooklm_producer.py"
PUBLISH_SH = ROOT / "automation" / "publish-notebooklm-resource.sh"
SPLITTER = ROOT / "automation" / "notebooklm-split-answer.py"

AI_ROOT = Path(os.environ.get("LAG_AI_MENTOR_ROOT", "/Users/haodong/Documents/GitHub/AI-Life-Mentor"))
INBOX = AI_ROOT / "notebooklm-resources"
PICGO = os.environ.get("LAG_PICGO_URL", "http://127.0.0.1:36677/upload")
# Production NotebookLM notebook written into result JSON. Rotation history:
# - 2026-09-10: 880ad454 set aside (source mixing), not reusable.
# - 2026-10-12: 2ce16a4b hit the source-count limit ("此笔记本已达到来源数量上限").
# - 2026-11-27: c8090f54 rotated out after ~478 studio cards and 148 sources made the app so
#   slow that exports failed en masse (deck downloads stuck as partial files, asset capture got
#   no 200 body, mindmap export timed out on CDP). The old notebook is kept as-is: existing
#   assets still reference its sources, so do not delete them.
# - 2026-12-30: a136176d hit the source-count limit (501 sources; the page showed
#   "此笔记本已达到来源数量上限" and the add-source button was disabled) after 1633 studio
#   cards. Rotated to a fresh empty notebook (f2f44865, named 工作本 2026-12); the old
#   notebook is kept as-is because existing assets still reference its sources.
# Override with LAG_NOTEBOOK_URL when rotating again.
NOTEBOOK_URL = os.environ.get(
    "LAG_NOTEBOOK_URL",
    "https://notebook.google.com/notebook/f2f44865-f97c-4559-a48e-41b94b825504")

ICON = {"infographic": "stacked_bar_chart", "mindmap": "flowchart", "slides": "slides"}
# The deck card's leading icon text was `tablet` until 2026-12-08, when every deck card in the
# production notebook started rendering as `slides …` (Material Symbols rename, not a data
# change; 517 cards at that moment). A card generated before the rename can still be the newest
# deck in the panel, so both spellings count as this artifact type instead of failing a whole
# item at the card wait (observed: item youtube-Xd3M94487MA burned its 2700 s cap).
ICON_ALIASES = {"slides": ("slides", "tablet"), "tablet": ("slides", "tablet")}
# Wording NotebookLM uses in an artifact card that failed to generate; used to fail fast
# with the real reason instead of waiting out the card cap.
KIND_WORDS = {"stacked_bar_chart": "信息图", "flowchart": "思维导图",
              "slides": "演示文稿", "tablet": "演示文稿"}
GENERATING_RE = re.compile(r"正在生成|生成中|Generating", re.I)
FAILURE_RE = re.compile(r"未能生成|生成失败|Failed to generate", re.I)


def now() -> str:
    return dt.datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M:%S%z")


def stamp() -> str:
    return dt.datetime.now().strftime("%Y%m%d%H%M%S")


def run(cmd: list[str], *, timeout: int = 900, check: bool = True,
        decode_stage: str | None = None) -> subprocess.CompletedProcess:
    env = {**os.environ, "LAG_CDP_PORT": os.environ.get("LAG_CDP_PORT", "9222")}
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env)
    except UnicodeDecodeError as exc:
        # A pipe write that lost its tail (2026-12-11) surfaces here first, before any JSON
        # parsing, so name the stage explicitly: otherwise the caller's stage variable turns
        # an unreadable channel into a "generation" failure and hides the real cause.
        raise StageError(
            f"command output is not complete UTF-8 (likely a truncated pipe write): "
            f"{' '.join(str(c) for c in cmd)}: {exc}", decode_stage) from exc
    if check and proc.returncode != 0:
        raise StageError(f"command failed ({proc.returncode}): {' '.join(str(c) for c in cmd)}\n{proc.stdout[-1500:]}\n{proc.stderr[-1500:]}")
    return proc


class StageError(RuntimeError):
    def __init__(self, message: str, stage: str | None = None):
        super().__init__(message)
        self.stage = stage


class Item:
    def __init__(self, resource_id: str, item_dir: Path):
        self.resource_id = resource_id
        self.dir = item_dir
        self.artifacts_dir = item_dir / "artifacts"
        self.artifacts_dir.mkdir(parents=True, exist_ok=True)
        self.log: list[dict] = []
        self.claim: dict = {}
        self.imported_title = ""
        self.cards: dict[str, str] = {}
        self.match_n: dict[str, int] = {}
        self.uploads: dict[str, dict] = {}
        self.deck_route = "page-asset-capture"
        self.mindmap_verification: dict = {}

    def note(self, stage: str, detail) -> None:
        entry = {"stage": stage, "at": now(), "detail": detail}
        self.log.append(entry)
        print(f"[{stage}] {json.dumps(detail, ensure_ascii=False)[:300]}", flush=True)


def catalog_candidate(resource_id: str):
    """Resolve a resource_id through the producer's own candidate derivation.

    Deriving it here would risk drifting from the producer (the catalog stores
    canonicalUrl/accessVersions and resourceTopicIds, not resource_id/topic), so we
    reuse load_candidates directly.
    """
    for cand in producer.load_candidates(CATALOG):
        if cand.resource_id == resource_id:
            return cand
    raise SystemExit(f"resource_id is not a YouTube candidate in the catalog: {resource_id}")


def normalize_title(text: str) -> str:
    """Lower-case a title and collapse everything non-alphanumeric into single spaces."""
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", (text or "").lower()).strip()


def norm_tokens(text: str) -> set[str]:
    stop = {"the", "a", "an", "of", "in", "and", "to", "for", "on", "with", "how", "your", "you"}
    return {w for w in normalize_title(text).split() if len(w) > 2 and w not in stop}


def title_matches(catalog_title: str, source_title: str, threshold: float = 0.6) -> bool:
    """Fuzzy match: YouTube source titles are usually the catalog title, sometimes with
    punctuation or subtitle differences. Used both to reuse an already-imported source
    and to refuse a mis-identified import.

    Token overlap alone is not identity. GDC titles come in templates, and on 2026-09-18
    "Classic Game Postmortem: Ultima Online" overlapped "Classic Game Postmortem: 'Star Wars
    Galaxies'" on classic/game/postmortem — exactly 3 of the candidate's 5 tokens, i.e. the
    0.6 threshold — so the runner treated a different lecture as this candidate's source and
    stopped in the isolation stage. The character-level similarity is required as well, so a
    shared series prefix can never stand in for the distinctive part of the title.
    """
    want = norm_tokens(catalog_title)
    got = norm_tokens(source_title)
    if not want or not got:
        return catalog_title.strip() == source_title.strip()
    if len(want & got) / len(want) < threshold:
        return False
    # 2026-10-04: two candidates failed import with a REAL title that is the catalog
    # title plus affix words ("Metagame Balance" vs "Metagame Balance For eSports &
    # Fighting Games" at 0.53, "Micro Postmortems" vs "The GDC 2018 Micro Postmortems"
    # at 0.74). When the normalized catalog title is a contiguous substring of the
    # source title (or vice versa) the two differ only by affix words, so the
    # character guard adds nothing. Single-token catalogs keep the guard: one shared
    # word is not identity. The 09-18 series-template clash is unaffected (neither
    # side is a substring of the other).
    norm_cata = normalize_title(catalog_title)
    norm_src = normalize_title(source_title)
    if len(want) >= 2 and (norm_cata in norm_src or norm_src in norm_cata):
        return True
    # Measured on the real cases: every source currently in the production notebook matches
    # its candidate at 1.0, the documented punctuation/subtitle variant sits at 0.81, and the
    # 2026-09-18 series-template clash at 0.68 — 0.75 keeps a ~0.06 margin on both sides.
    return difflib.SequenceMatcher(None, normalize_title(catalog_title),
                                   normalize_title(source_title)).ratio() >= 0.75


def source_identity_ok(catalog_title: str, video_id: str, source_title: str) -> bool:
    """Decide whether a source-list entry is THIS candidate.

    NotebookLM renders a freshly added link source with its raw URL as the card title
    and only swaps in the real YouTube title once metadata resolves. Reading the card
    during that window is not a mis-import: the URL carries the candidate's video id,
    which identifies the source more precisely than any title comparison.

    Observed 2026-09-13 20:04-20:05: three consecutive items were recorded as
    `import-source` failures on that placeholder, although every source HAD been
    imported correctly, and the ledger still holds all three as `failed`. Fuzzy-matching
    the placeholder against the catalog title returns 0 overlap, so the guard converted
    a correct import into a false failure and spent one daily claim per item.
    """
    raw = (source_title or "").strip()
    if not raw:
        return False
    if title_matches(catalog_title, raw):
        return True
    # A URL-shaped card is the metadata placeholder: accept only an exact video-id match.
    if re.match(r"^https?://", raw, re.I):
        found = re.search(r"(?:v=|youtu\.be/|/shorts/|/embed/)([A-Za-z0-9_-]{6,})", raw)
        return bool(found) and bool(video_id) and found.group(1) == video_id
    return False


def isolate_name(imported_title: str, video_id: str) -> str:
    """The exact name the source-list checkbox carries, for the isolation step.

    The isolate adapter matches the name exactly, so a fragment must never be passed:
    two lectures can share a prefix and the wrong one would then be kept. When the card
    is still an unresolved URL placeholder, the video id is used instead — truncating
    "https://www.youtube.com/watch?v=..." to 28 characters would collide across every
    unresolved source in the notebook.
    """
    raw = (imported_title or "").strip()
    if re.match(r"^https?://", raw, re.I):
        return video_id
    return raw


def resolve_isolate_name(title: str, video_id: str, sources: list[str]) -> str:
    """The exact name to hand the isolate step, re-resolved from the LIVE source list.

    A freshly imported link source renders as its raw URL first and swaps in the real
    YouTube title once metadata resolves — and that swap can happen between the import step
    and the isolation step. On 2026-09-18 the runner passed the video id it captured at
    import time while the card had already become "Classic Game Postmortem: Ultima Online":
    the id matched nothing, isolation refused, and the item was recorded failed with a claim
    spent and no artifact attempted. Resolving the name here also means a card that resolved
    late is isolated by its real title, not by a placeholder.
    """
    matches = [s for s in sources if source_identity_ok(title, video_id, s)]
    if len(matches) != 1:
        raise StageError(
            f"expected exactly one source for this candidate before isolation, found {len(matches)}: "
            f"{json.dumps(matches, ensure_ascii=False)[:400]}", "isolate-source")
    return isolate_name(matches[0], video_id)


def placeholder_present(video_id: str, sources: list[str]) -> bool:
    """Whether this candidate's card is still an unresolved URL placeholder.

    Pure predicate over one source-list snapshot; the waiting loop below is the only
    caller in production. Kept separate so the decision is reviewable without a browser.
    """
    for s in sources:
        if not re.match(r"^https?://", (s or "").strip(), re.I):
            continue
        found = re.search(r"(?:v=|youtu\.be/|/shorts/|/embed/)([A-Za-z0-9_-]{6,})", s)
        if found and found.group(1) == video_id:
            return True
    return False


def await_source_settled(title: str, video_id: str, deadline_s: float = 180.0,
                         poll_s: float = 10.0) -> list[str]:
    """Wait out the URL-placeholder window and return a fresh source list.

    Observed 2026-09-27 00:45-00:49: two consecutive items imported as URL placeholders,
    resolved keep=video-id against the live list, then watched the card swap to its real
    YouTube title ("Tokyo Jungle and Japan" -> "Tokyo Jungle and Japan's Gaming Potential")
    during the minutes-long deselect loop — the video-id keep matched nothing anymore and
    isolation refused with the claim already spent. The real title never changes again once
    set, so isolating against it is stable: poll until this candidate's URL card is gone
    (fast path — an already-resolved import returns immediately), then hand back a freshly
    read list for resolve_isolate_name. Empty reads are panel glitches, not settled state;
    at the deadline the last non-empty list is returned and the old behavior applies.
    """
    last: list[str] = []
    end = time.time() + deadline_s
    while True:
        sources = list_sources()
        if sources:
            last = sources
            if not placeholder_present(video_id, sources):
                return list_sources() or sources
        if time.time() >= end:
            return last
        time.sleep(poll_s)


# Terms that once caught a real cross-source mix (2026-09-13: a Fallout 4 lecture shared
# the production notebook with the item being produced). A keyword hit is only a
# tripwire, never a verdict: on 2026-09-20 the Darkest Dungeon lecture "A Torch in the
# Dark" legitimately used Fallout 4 as an example, and the old hard fail burned a daily
# claim on a correct summary. A hit now triggers one verification question against the
# same isolated single source; only a denial (or an evasive answer) fails the item.
SUSPECT_SOURCE_TERMS = ["辐射4", "Fallout"]

DENIAL_RE = re.compile(r"未提到|没有提到|未提及|没有提及|不包含|does not mention|not mentioned|no mention", re.I)


def find_suspect_terms(summary: str, boundary: str) -> list[str]:
    """Return the tripwire terms present in the summary/boundary (order-stable)."""
    text = (summary or "") + (boundary or "")
    return [t for t in SUSPECT_SOURCE_TERMS if t in text]


def suspect_evidence_verdict(probe_answer: str, terms: list[str]) -> tuple[bool, str]:
    """Judge the source's own answer about whether it mentions the suspect terms.

    Pass only when the answer quotes the term back with no denial: the isolated source
    itself then confirms the mention is source-supported (the 2026-09-20 Darkest Dungeon
    case). Denial, or an answer that neither confirms nor denies, fails safe — a failed
    item keeps its evidence and can be retried explicitly, while a contaminated ready
    would enter the consumer pipeline.
    """
    answer = probe_answer or ""
    quoted = [t for t in terms if t in answer]
    denied = bool(DENIAL_RE.search(answer))
    if quoted and not denied:
        return True, f"source confirms with verbatim mention: {'/'.join(quoted)}"
    if denied:
        return False, "source denies the mention (cross-source contamination)"
    return False, "answer neither confirms nor denies the mention (unverified)"


def list_sources() -> list[str]:
    proc = run(["node", str(BROWSER / "nblm-list-sources.cjs")], check=False)
    try:
        return json.loads(proc.stdout.strip().splitlines()[-1]).get("sources", [])
    except Exception:
        return []


def studio_payload(proc: subprocess.CompletedProcess, what: str) -> dict:
    """Return the Studio list JSON a browser step printed, or raise StageError.

    A read that failed must never be reported as an empty list. On 2026-09-17 the runner
    waited out the whole card cap and reported "no card of this type appeared" while all
    three artifacts were in the notebook; swallowing a channel error into `[]` is exactly
    how an observation failure turns into a fabricated "the server produced nothing".
    """
    for line in reversed(proc.stdout.strip().splitlines()):
        try:
            payload = json.loads(line)
        except Exception:  # noqa: BLE001 - not every output line is JSON
            continue
        if isinstance(payload, dict) and isinstance(payload.get("artifacts"), list):
            return payload
    raise StageError(
        f"{what} could not be read (rc={proc.returncode}): "
        f"{proc.stdout[-300:]} {proc.stderr[-300:]}", "studio-read")


def studio_cards(*, require_items: bool = False, what: str = "studio card list") -> list[str]:
    """Read the Studio artifact cards; raise instead of returning a fake empty list.

    "The panel answered with zero cards" is not the same fact as "the notebook has no
    artifacts". On 2026-09-17 the wait spent its whole 1200s cap reading an empty list from
    a panel that was not rendering its list at all, reported "no card of this type
    appeared", and left a finished artifact in the notebook. A payload that says the panel
    itself is missing is therefore an unreadable channel, and the pre-generation baseline
    refuses an empty answer outright: an empty baseline makes every older card look new.
    """
    proc = run(["node", str(BROWSER / "nblm-studio-list.cjs"), "--json"], timeout=660,
               check=False, decode_stage="studio-read")
    payload = studio_payload(proc, what)
    cards = payload["artifacts"]
    detail = json.dumps({k: v for k, v in payload.items() if k != "artifacts"},
                        ensure_ascii=False)[:220]
    if not cards and payload.get("panel") is False:
        raise StageError(f"{what}: the Studio panel is not rendering ({detail})", "studio-read")
    if not cards and require_items:
        # A freshly rotated production notebook genuinely has no cards yet: with zero
        # sources no artifact can exist (rotation 2026-10-12 to c8090f54). A failed
        # source read must never pass as "empty", so require rc==0 plus a list here;
        # any other shape keeps the old refusal. Notebooks that already hold sources
        # but show zero cards keep the old refusal too (frozen-panel risk).
        proc_src = run(["node", str(BROWSER / "nblm-list-sources.cjs")], timeout=480,
                       check=False, decode_stage="studio-read")
        try:
            src_payload = json.loads(proc_src.stdout.strip().splitlines()[-1])
            src_ok = proc_src.returncode == 0 and isinstance(src_payload.get("sources"), list)
            n_sources = len(src_payload.get("sources", [])) if src_ok else -1
        except Exception:  # noqa: BLE001 - unreadable source read is not "empty"
            src_ok, n_sources = False, -1
        if src_ok and n_sources == 0:
            return []
        raise StageError(f"{what}: the panel returned no artifact cards ({detail})", "studio-read")
    return cards


def refresh_studio_list(*, settle_ms: int = 12000) -> list[str]:
    """Force a page reload, then return the freshly rendered card list."""
    proc = run(["node", str(BROWSER / "nblm-studio-list.cjs"), "--json", "--reload",
                f"--settle-ms={settle_ms}"], timeout=900, check=False, decode_stage="studio-read")
    payload = studio_payload(proc, "studio card list after reload")
    if not payload.get("reloaded"):
        # The script only reloads on request; if it says otherwise the panel state is not
        # the one this function promises, so do not pretend the freeze was cleared.
        raise StageError(f"studio reload did not happen: {json.dumps(payload, ensure_ascii=False)[:200]}",
                         "studio-read")
    return payload["artifacts"]


CARD_RE = re.compile(r"^(?P<icon>[a-z_]+)(?:未读)?\s*(?P<title>.*?)\s*\d+\s*个来源")


def parse_card(card: str) -> tuple[str, str]:
    """Split a Studio card string into (icon, title).

    Card strings embed a RELATIVE age ("· 16 分钟前"), so two readings of the same card
    differ as text. Comparing raw strings therefore fails to recognise already-known
    cards, and a stale card from the previous item gets mistaken for the new one
    (observed 2026-09-13, where item 2's export targeted item 1's artifacts).

    The unread badge sits between the icon and the title, and it only appears on cards
    the operator has not opened — which is exactly the case for a card this run just
    generated. The icon class is ASCII, so restricting it to [a-z_]+ keeps 未读 out of
    the icon: leaving it in made the icon '<icon>未读', which never equals ICON[kind],
    so every freshly generated card looked like it did not exist and two items were
    recorded as generation failures on 2026-09-14 while their artifacts were fine.
    """
    m = CARD_RE.match(card.strip())
    if m:
        return (m.group("icon"), m.group("title").strip())
    return ("", card.strip())


AGE_RE = re.compile(r"·\s*(?P<age>刚刚|(?P<num>\d+)\s*(?P<unit>分钟|小时|天)前)")


def card_age_minutes(text: str) -> float | None:
    """Parse a Studio card's relative age into minutes, or None when unknown.

    Only relative ages young enough to appear in the panel are parsed; absolute dates
    ("2026年9月20日"), "昨天" and anything truncated off the 90-char card string read
    as old, which is exactly what they are next to a card this run just generated.
    """
    m = AGE_RE.search(text)
    if not m:
        return None
    if m.group("age") == "刚刚":
        return 0.0
    num = int(m.group("num"))
    return float(num) * {"分钟": 1, "小时": 60, "天": 1440}[m.group("unit")]


def find_new_card(icon: str, known: Mapping[tuple[str, str], int], cards: list[str], *,
                  baseline_at: float | None = None, now: float | None = None,
                  age_slack_min: float = 5.0) -> tuple[str, int] | None:
    """Locate this run's new artifact card and its position among same-title matches.

    Returns (title, match_n) where match_n is 1-based: the new card is the match_n-th
    Studio card whose text contains the title, which is exactly what the export scripts
    open when given --match-n. None when no new card of this icon type is present.

    A new card can share its exact (icon, title) with a historical card (observed
    2026-09-23: a fresh mind map titled exactly like one from three days earlier, in a
    notebook holding 114 cards). The baseline therefore holds one COUNT per key, not a
    mere presence flag: a key with one more live occurrence than the baseline recorded
    means a new card arrived; the occurrence is picked by the unread badge first (a fresh
    card was never opened) and by youngest relative age second.

    Counting is the whole point. Until 2026-11-15 the baseline was a set, so a title the
    notebook ALREADY held twice could never be told apart from a title that had just
    grown a second copy: `len(raws) - 1 >= 1` stayed true on every read and the FIRST
    matching key won even when it was a 12-day-old duplicate. Four consecutive items
    (11-12, 11-13, 11-14, 11-15) were recorded as card-identity failures because the
    wait returned the stale GDCA infographic card with `refreshes: 0` while the real
    artifact was still generating.

    The age guard is the second half. A panel that is mid-render can under-report the
    baseline (Studio was read as 195 cards, then 186 one step later), which would leave
    a phantom surplus. A card this run generated cannot be older than the elapsed window
    since the baseline was taken, so a chosen card whose relative age exceeds that window
    plus `age_slack_min` is not ours — keep looking instead of exporting the wrong
    artifact. An unparsable age (absolute date, "昨天") counts as old here: a fresh card
    always carries 刚刚/N 分钟前.
    """
    occurrences: dict[tuple[str, str], list[str]] = {}
    for raw in cards:
        text = raw.strip()
        if GENERATING_RE.search(text):
            continue
        parsed = parse_card(text)
        if FAILURE_RE.search(text):
            continue  # fresh failures are classify_cards' business, not a finished card
        if parsed[0] not in ICON_ALIASES.get(icon, (icon,)) or not parsed[1]:
            continue
        occurrences.setdefault(parsed, []).append(text)
    window_min = None
    if baseline_at is not None:
        window_min = max(0.0, ((now if now is not None else time.time()) - baseline_at) / 60.0) \
            + max(0.0, age_slack_min)
    for key, raws in occurrences.items():
        if len(raws) - int(known.get(key, 0)) < 1:
            continue
        title = key[1]
        if not known.get(key, 0):
            chosen = raws[0]
        else:
            unread = [r for r in raws if "未读" in r.split(title)[0]]
            pool = unread or raws
            ages = [(card_age_minutes(r), i) for i, r in enumerate(pool)]
            chosen = pool[min(ages, key=lambda a: (a[0] is None, a[0] or 0.0))[1]]
        if window_min is not None:
            age = card_age_minutes(chosen)
            if age is None or age > window_min:
                continue  # older than this item's generation window: not ours
        matches = [c.strip() for c in cards if title in c.strip()]
        return (title, matches.index(chosen) + 1)
    return None


def card_timeout() -> int:
    """Seconds to wait for one artifact card, overridable per run.

    1200s was the original guess. On 2026-09-14 all three cards for one item were still
    "正在生成" 30 minutes after submission with no throttle message, so the cap expired
    while the server was still working and the item was recorded as a generation failure
    even though nothing had actually failed. On 2026-09-15 a slide deck that had produced a
    complete summary, infographic and mind map was still generating at 1200s too (that one
    later reported a server-side failure, which the card loop below now surfaces directly
    instead of waiting). Completed decks on this account have taken about 27 minutes, so the
    cap must sit above that; the periodic refresh keeps a frozen list from being trusted.
    """
    return int(os.environ.get("LAG_CARD_TIMEOUT_SEC", "2700"))


def classify_cards(icon: str, known: Mapping[tuple[str, str], int], cards: list[str], *,
                   baseline_at: float | None = None, now: float | None = None) -> tuple[str, str]:
    """Turn one Studio snapshot into a decision for the artifact we are waiting for.

    Returns (state, detail) with state in {ready, generating, failure, absent}.

    A still-generating artifact is NOT rendered in the finished card shape. On 2026-09-17
    the panel showed "sync正在生成信息图…基于 1 个来源": icon `sync`, with the artifact type
    inside the title. The old code compared the icon first and `continue`d on every
    mismatch, so the "still generating" branch underneath was unreachable for our own
    artifact: the wait ran out and reported "no card of this type appeared", which reads as
    "the server produced nothing" and is the opposite of what the page said. Match the
    generating and failure rows by their type word BEFORE matching the finished card.
    """
    detail = "no card of this type appeared"
    word = KIND_WORDS.get(icon, "")
    for raw in cards:
        text = raw.strip()
        if GENERATING_RE.search(text):
            if word and word in text:
                detail = f"still generating: {text[:120]}"
            continue
        parsed = parse_card(text)
        if FAILURE_RE.search(text):
            # A server-side failure replaces the card and never becomes a card of the
            # requested type, so waiting out the cap would hide the real reason (observed
            # 2026-09-15: "未能生成演示文稿。请试试其他内容。"). Only rows that were not in the
            # pre-generation baseline count, so an older error row cannot fail a fresh item.
            if word and word in text and not known.get(parsed, 0):
                return ("failure", text[:200])
            continue
    found = find_new_card(icon, known, cards, baseline_at=baseline_at, now=now)
    if found is not None:
        return ("ready", found[0])
    return ("generating" if detail.startswith("still generating") else "absent", detail)


def wait_for_card_events(icon: str, known: Mapping[tuple[str, str], int], *, timeout: float,
                         stale_after: float, poll: float, read_cards, refresh_cards,
                         baseline_at: float | None = None,
                         clock=time.time, sleep=time.sleep, on_event=None) -> str:
    """Card wait as a pure decision walk, so tests replay it without a browser.

    Two observation defects produced false generation failures and each burned daily
    claims; both are handled here:

    * 2026-09-14 — a freshly generated card carries a "未读" badge, which the icon regex
      folded into the icon, so no new card ever matched (fixed in parse_card).
    * 2026-09-17 — the Studio list can stop reflecting the server. The panel kept showing
      the snapshot from while the artifact was still generating; the read immediately
      after the failure returned all three finished cards from the same list. Only a page
      reload has ever cleared that, so a list whose parsed card set has not moved for
      `stale_after` seconds is reloaded, and the timeout path reloads once more before
      giving up. Generation is server-side: a reload cannot cancel it. It DOES reset the
      source-panel selection to ALL sources, which is safe here because it only happens
      after the three generations were submitted — the caller logs every reload.
    """
    deadline = clock() + timeout
    last_seen = "no card of this type appeared"
    fingerprint: frozenset | None = None
    unchanged_since = clock()
    refreshes = 0
    last_refresh = 0.0
    last_read_error = ""

    while True:
        try:
            cards = read_cards()
            last_read_error = ""
        except StageError as exc:
            # An unreadable panel is not evidence about the artifact. Keep trying through
            # the refresh path and say so if the cap runs out.
            cards = []
            last_read_error = str(exc)
        state, detail = classify_cards(icon, known, cards, baseline_at=baseline_at, now=clock())
        if state == "ready":
            found = find_new_card(icon, known, cards, baseline_at=baseline_at, now=clock())
            match_n = found[1] if found is not None else 1
            if on_event:
                on_event("card-ready", {"card": detail, "refreshes": refreshes, "match_n": match_n})
            return detail
        if state == "failure":
            raise StageError(f"{icon} card reported a generation failure: {detail}", "generation")
        last_seen = detail or last_seen

        observed = frozenset(parse_card(c) for c in cards)
        if observed != fingerprint:
            fingerprint = observed
            unchanged_since = clock()
        expired = clock() >= deadline
        # An empty list is a panel that is not showing its artifacts, not a panel that has
        # none, so it must not buy four quiet minutes: refresh it as soon as it is seen.
        blank = not cards
        stale = clock() - unchanged_since >= stale_after
        if blank and clock() - last_refresh < 60:
            blank = False  # already refreshed a moment ago; give the app time to finish
        if expired or stale or blank:
            if on_event:
                on_event("studio-refresh", {
                    "reason": ("timeout-final-refresh" if expired else
                               "studio list empty" if blank else "list unchanged"),
                    "unchanged_sec": int(clock() - unchanged_since),
                    "cards": len(cards), "read_error": last_read_error or None,
                    "source_selection_reset": True})
            try:
                refreshed = refresh_cards()
                last_read_error = ""
            except StageError as exc:
                refreshed = []
                last_read_error = str(exc)
            refreshes += 1
            last_refresh = clock()
            state, detail = classify_cards(icon, known, refreshed, baseline_at=baseline_at, now=clock())
            if state == "ready":
                found = find_new_card(icon, known, refreshed, baseline_at=baseline_at, now=clock())
                match_n = found[1] if found is not None else 1
                if on_event:
                    on_event("card-ready", {"card": detail, "refreshes": refreshes,
                                            "after_refresh": True, "match_n": match_n})
                return detail
            if state == "failure":
                raise StageError(f"{icon} card reported a generation failure: {detail}", "generation")
            last_seen = detail or last_seen
            fingerprint = frozenset(parse_card(c) for c in refreshed)
            unchanged_since = clock()
            if expired:
                # Say what was actually observed: a card that is still generating has not
                # failed, it is unfinished, and the distinction decides how it is handled.
                detail_note = f"; last read error: {last_read_error}" if last_read_error else ""
                raise StageError(
                    f"{icon} card was not ready after {int(timeout)}s ({last_seen}; "
                    f"cards={len(refreshed)} after {refreshes} forced studio refresh(es){detail_note})",
                    "generation")

        sleep(poll)


def wait_for_card(icon: str, known: Mapping[tuple[str, str], int], timeout: int | None = None,
                  on_event=None, baseline_at: float | None = None) -> tuple[str, int]:
    """Wait until a NEW card of the given icon type finishes generating.

    Returns (title, match_n): match_n positions the card among same-title matches for
    the export scripts' --match-n, so a new card sharing its exact title with a
    historical card still exports the right one (2026-09-23 artifact-identity).
    """
    holder: dict = {}

    def capture(name: str, detail: dict) -> None:
        if name == "card-ready":
            holder["match_n"] = detail.get("match_n", 1)
        if on_event:
            on_event(name, detail)

    title = wait_for_card_events(
        icon, known,
        timeout=card_timeout() if timeout is None else timeout,
        stale_after=float(os.environ.get("LAG_CARD_STALE_SEC", "240")),
        poll=float(os.environ.get("LAG_CARD_POLL_SEC", "15")),
        read_cards=studio_cards, refresh_cards=refresh_studio_list, on_event=capture,
        baseline_at=baseline_at)
    return (title, holder.get("match_n", 1))


def mindmap_verification(stdout: str) -> dict:
    """Read the real expand-all evidence out of nblm-export-mindmap.cjs output.

    The published contract's `expansion_verification` must describe what the viewer
    actually showed. Writing "observed_depth": 3 as a constant would assert a check nobody
    performed, so the numbers come from the export step that performs it: it clicks
    "Expand all nodes", counts the remaining collapse affordances, counts the text columns
    (depth below the root), and re-counts to prove the render settled.
    """
    m = re.search(r"^VERIFY: (\{.*\})$", stdout, re.M)
    d = re.search(r"^DEPTH_BELOW_ROOT: (\d+)$", stdout, re.M)
    if not m or not d:
        raise StageError("mindmap export did not report its viewer verification", "export")
    verify = json.loads(m.group(1))
    if verify.get("expandAffordances") != 0 or not verify.get("renderStable"):
        raise StageError(f"mindmap viewer verification incomplete: {verify}", "export")
    return {
        "method": "notebooklm-viewer",
        "action": "全部展开",
        "observed_depth": int(d.group(1)),
        "collapsed_node_count": int(verify["expandAffordances"]),
        "content_node_count": int(verify.get("contentNodes", 0)),
        "render_stable": bool(verify.get("renderStable")),
    }


def picgo_upload(path: Path) -> str:
    body = json.dumps({"list": [str(path)]}).encode()
    req = urllib.request.Request(PICGO, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as resp:
        payload = json.loads(resp.read().decode())
    if not payload.get("success"):
        raise StageError(f"PicGo reported failure: {payload}", "upload")
    result = payload.get("result")
    url = result if isinstance(result, str) else (result or [""])[0]
    if not url.startswith("http"):
        raise StageError(f"PicGo returned no URL: {payload}", "upload")
    return url


def verify_remote(url: str, local: Path) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "curl/8"})
    with urllib.request.urlopen(req, timeout=300) as resp:
        remote = resp.read()
        ctype = resp.headers.get("Content-Type")
        status = resp.status
    local_bytes = local.read_bytes()
    return {
        "http_status": status,
        "content_type": ctype,
        "remote_bytes": len(remote),
        "local_bytes": len(local_bytes),
        "sha256_match": hashlib.sha256(remote).hexdigest() == hashlib.sha256(local_bytes).hexdigest(),
        "git_blob": hashlib.sha1(f"blob {len(local_bytes)}\0".encode() + local_bytes).hexdigest(),
    }


def identity_check_command() -> int:
    """Answer identity questions from stdin so tests exercise THIS rule, not a copy.

    Reads [{"catalog_title","video_id","source_title"}...], writes a boolean per entry.
    Deliberately dependency-free: no browser, no network, no state, no ledger.
    """
    cases = json.loads(sys.stdin.read() or "[]")
    results = [source_identity_ok(c["catalog_title"], c["video_id"], c["source_title"]) for c in cases]
    json.dump(results, sys.stdout)
    sys.stdout.write("\n")
    return 0


def parse_cards_command() -> int:
    """Parse raw Studio card strings from stdin; used by tests to exercise parse_card."""
    cards = json.loads(sys.stdin.read() or "[]")
    json.dump([list(parse_card(c)) for c in cards], sys.stdout)
    sys.stdout.write("\n")
    return 0


def isolate_name_command() -> int:
    """Resolve the isolation name from stdin; used by tests to exercise THIS rule.

    Input: [{"catalog_title","video_id","sources":[...]}...]
    Output: [{"name": "..."}] or [{"error": "..."}] per case. No browser, no ledger.
    """
    cases = json.loads(sys.stdin.read() or "[]")
    out: list[dict] = []
    for case in cases:
        try:
            out.append({"name": resolve_isolate_name(case["catalog_title"], case["video_id"],
                                                      case.get("sources") or [])})
        except StageError as exc:
            out.append({"error": str(exc)})
    json.dump(out, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


def wait_plan_command() -> int:
    """Replay the card wait over recorded Studio snapshots; used by tests.

    Input (stdin): {"icon", "known": [[icon,title]...], "reads": [[card,...], ...],
                    "timeout_sec", "stale_after_sec", "poll_sec", "baseline_at"?}

    `known` is a list whose duplicates are meaningful: it seeds the same per-key counts the
    production baseline (a Counter over the pre-generation card list) holds, so a title the
    notebook already contains twice stays "already known twice" during the replay.
    A "read" is one whole Studio snapshot. `refresh` re-reads the current snapshot (the
    page reload itself is what production does; the snapshot index still advances, which
    is how a frozen panel is modelled). Output: what the production decision walk did.
    No browser, no network, no ledger.
    """
    plan = json.loads(sys.stdin.read() or "{}")
    reads = plan.get("reads") or []
    events: list[dict] = []
    clock = {"t": 1000.0, "i": 0, "refreshes": 0}
    seen: list[str] = []

    def current() -> list[str]:
        # Each read/refresh consumes the next recorded snapshot; once the recording is
        # exhausted the panel keeps showing the last one, which is what a frozen list is.
        if not reads:
            return []
        idx = min(clock["i"], len(reads) - 1)
        clock["i"] += 1
        return list(reads[idx])

    def read_cards() -> list[str]:
        cards = current()
        seen.append("read")
        return cards

    def refresh_cards() -> list[str]:
        clock["refreshes"] += 1
        cards = current()
        seen.append("refresh")
        return cards

    def sleep(seconds: float) -> None:
        clock["t"] += float(seconds)

    def fake_clock() -> float:
        return clock["t"]

    payload: dict = {"reads": 0, "refreshes": 0, "events": events}
    try:
        title = wait_for_card_events(
            plan["icon"], Counter(tuple(x) for x in plan.get("known", [])),
            timeout=float(plan.get("timeout_sec", 900)),
            stale_after=float(plan.get("stale_after_sec", 240)),
            poll=float(plan.get("poll_sec", 15)),
            read_cards=read_cards, refresh_cards=refresh_cards, clock=fake_clock, sleep=sleep,
            baseline_at=(float(plan["baseline_at"]) if plan.get("baseline_at") is not None else None),
            on_event=lambda name, detail: events.append({"event": name, **detail}))
        payload.update({"result": "ready", "title": title, "reads": seen.count("read"),
                        "refreshes": seen.count("refresh")})
    except StageError as exc:
        payload.update({"result": "failure", "stage": exc.stage, "message": str(exc),
                        "reads": seen.count("read"), "refreshes": seen.count("refresh")})
    json.dump(payload, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


def suspect_verdict_command() -> int:
    """Judge suspect-term verification answers from stdin; used by tests to exercise THIS rule.

    Input: [{"summary","boundary","probe_answer"}...]
    Output per case: {"terms": [...], "passed": bool, "reason": "..."}.
    No browser, no network, no ledger.
    """
    cases = json.loads(sys.stdin.read() or "[]")
    out: list[dict] = []
    for case in cases:
        terms = find_suspect_terms(case.get("summary") or "", case.get("boundary") or "")
        if not terms:
            out.append({"terms": [], "passed": True, "reason": "no suspect term, nothing to verify"})
            continue
        passed, reason = suspect_evidence_verdict(case.get("probe_answer") or "", terms)
        out.append({"terms": terms, "passed": passed, "reason": reason})
    json.dump(out, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


def ask_single_source(item: Item, prompt: str, outfile: str, stage: str,
                      *, min_length: int = 800) -> str:
    """Ask the isolated single-source chat one question; return the extracted answer text.

    The ask/extract pair is the same one the summary stage uses, factored out so the
    suspect-term verification below questions the identical grounding instead of
    re-implementing the channel read.

    nblm-ask.cjs and nblm-extract-answer.cjs count every assistant card, not only long
    summaries containing 来源边界. A short verification reply can omit that heading, so
    pass min_length=1 for the suspect probe while keeping the long-summary floor (800) for
    the summary itself. (2026-12-24: the old content filter missed the real 1,344-char
    Fallout confirmation and failed a valid item.)
    """
    ask = run(["node", str(BROWSER / "nblm-ask.cjs"), prompt, "--timeout-sec=300"], timeout=700, check=False)
    before_match = re.search(r"ANSWERS_BEFORE=(\d+)", ask.stdout)
    before = int(before_match.group(1)) if before_match else 0
    if ask.returncode not in (0, 2):
        raise StageError(f"ask failed: {ask.stdout[-400:]} {ask.stderr[-400:]}", stage)
    out = item.dir / outfile
    run(["node", str(BROWSER / "nblm-extract-answer.cjs"), str(out),
         f"--min-count={before + 1}", "--timeout-sec=420",
         f"--min-length={min_length}"], timeout=900)
    return out.read_text(encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--resource-id")
    ap.add_argument("--identity-check", action="store_true",
                    help="read identity cases as JSON on stdin and print booleans; does not touch the ledger")
    ap.add_argument("--parse-cards", action="store_true",
                    help="read raw Studio card strings as JSON on stdin and print [icon, title] pairs")
    ap.add_argument("--isolate-name", action="store_true",
                    help="resolve the isolation name for source lists given as JSON on stdin")
    ap.add_argument("--wait-plan", action="store_true",
                    help="replay the card-wait decision over recorded Studio snapshots on stdin")
    ap.add_argument("--suspect-verdict", action="store_true",
                    help="judge suspect-term verification answers given as JSON on stdin")
    ap.add_argument("--state-dir", default=os.environ.get("LAG_NOTEBOOKLM_STATE_DIR", str(Path.home() / ".local/state/learn-about-games/notebooklm-daily")))
    ap.add_argument("--item-dir")
    ap.add_argument("--generation-run-id", help="resume an already-claimed run instead of claiming again")
    args = ap.parse_args()

    if args.identity_check:
        return identity_check_command()
    if args.parse_cards:
        return parse_cards_command()
    if args.isolate_name:
        return isolate_name_command()
    if args.wait_plan:
        return wait_plan_command()
    if args.suspect_verdict:
        return suspect_verdict_command()
    if not args.resource_id:
        ap.error("--resource-id is required unless a test-only mode (--identity-check, --parse-cards, --isolate-name, --wait-plan, --suspect-verdict) is used")

    state = Path(args.state_dir)
    cand = catalog_candidate(args.resource_id)
    title = cand.title
    video_id = cand.video_id
    source_url = cand.source_url
    topic = cand.topic

    item_dir = Path(args.item_dir) if args.item_dir else state / "runs" / f"{dt.datetime.now().strftime('%Y-%m-%dT%H%M%S%z')}-item-{video_id}"
    item = Item(args.resource_id, item_dir)
    print(f"ITEM {args.resource_id} | {title} | topic={topic} | dir={item_dir}", flush=True)

    stage = "deck-availability"
    try:
        # 0) Refuse to spend a claim when the deck feature cannot generate right now.
        # A deck is one of the three required artifacts, so a throttled deck makes the
        # item impossible; finding that out after claiming wastes one of ten daily claims
        # (observed 2026-09-13). This probe opens and closes a dialog only.
        if not args.generation_run_id:
            # 0a) Is the source already in the production notebook? Never spend a claim to
            # re-import one. This is a read-only lookup and never fails the item: a failed
            # lookup is reported as unknown rather than as "source absent".
            pre_state = "unknown"
            try:
                pre_sources = list_sources()
                if any(source_identity_ok(title, video_id, t) for t in pre_sources):
                    pre_state = "present"
                elif pre_sources:
                    pre_state = "absent"
            except Exception as exc:  # noqa: BLE001 - advisory only, must not abort the item
                pre_state = f"unknown: {exc}"
            item.note("pre-claim-source-lookup", {"state": pre_state})

            # 0b) Put the Studio panel back in list mode first, AND prove the card list is
            # actually readable. The previous item's export leaves one of its artifact
            # viewers open, and an open viewer hides the create buttons, so the deck probe
            # below reports a false "unavailable" and stops the whole batch for a UI reason
            # (observed 2026-09-15). Reading strictly also keeps the 2026-09-17 failure
            # honest: an unreadable panel is a run-level channel problem and must stop the
            # item BEFORE a claim, not surface later as "the server made no card".
            # Read it under its own stage: a channel that cannot be read is an observation
            # failure, so it must not be written into the ledger as a generation failure
            # (2026-12-11: the label became deck-availability, then generation after a claim).
            stage = "studio-read"
            normalised = studio_cards(require_items=True, what="pre-claim studio card list")
            item.note("pre-claim-studio-list", {"cards": len(normalised)})

            stage = "deck-availability"
            probe = run(["node", str(BROWSER / "nblm-deck-available.cjs")], timeout=360, check=False)
            try:
                avail = json.loads(probe.stdout.strip().splitlines()[-1])
            except Exception:
                avail = {"available": False, "reason": f"deck probe unreadable: {probe.stdout[-200:]}{probe.stderr[-200:]}"}
            item.note(stage, avail)
            if not avail.get("available"):
                raise StageError("deck feature unavailable before claim: " + str(avail.get("reason")), stage)

            # 0c) Can the chat answer? The summary stage asks the notebook a question, so a
            # rate limited chat makes the item impossible — and the limit only becomes
            # visible when the question is sent, i.e. after the claim is spent (observed
            # 2026-09-16: "已达到 AI 用量限额。12:38 PM 之后，所有功能都将可用。"). This probe
            # is a page read: it sends nothing and consumes no quota.
            chat = run(["node", str(BROWSER / "nblm-chat-available.cjs")], timeout=360, check=False)
            try:
                chat_state = json.loads(chat.stdout.strip().splitlines()[-1])
            except Exception:
                chat_state = {"available": False,
                              "reason": f"chat probe unreadable: {chat.stdout[-200:]}{chat.stderr[-200:]}"}
            item.note("chat-availability", chat_state)
            if not chat_state.get("available"):
                raise StageError("chat unavailable before claim: " + str(chat_state.get("reason")), "chat-availability")

        # 1) claim (or resume a claim opened by an explicit retry)
        stage = "claim"
        if args.generation_run_id:
            run_id = args.generation_run_id
            item.claim = {"generation_run_id": run_id}
            item.note("claim", {"generation_run_id": run_id, "resumed": True})
        else:
            proc = run([sys.executable, str(PRODUCER), "claim", "--catalog", str(CATALOG), "--inbox", str(INBOX),
                        "--state-dir", str(state), "--resource-id", args.resource_id])
            item.claim = json.loads(proc.stdout)
            run_id = item.claim["generation_run_id"]
            item.note("claim", {"generation_run_id": run_id, "claimed_at": item.claim["claimed_at"]})

        # 2) make sure the Studio panel is in list mode before touching anything.
        # An open artifact viewer (left over from the previous item's export) would make
        # the generator reload the page, and a reload resets the source selection to ALL
        # sources — which silently grounds an artifact in every lecture in the notebook.
        stage = "ensure-list"
        # Wait until no artifact is mid-generation. Otherwise a previous item's card can
        # finish AFTER our baseline is taken, and wait_for_card would then claim it as
        # ours, exporting the wrong lecture's artifact.
        idle_deadline = time.time() + 900
        # An empty baseline would make every older card look like this item's new card, so
        # the baseline read refuses an empty answer (that is the 2026-09-13 wrong-artifact
        # failure mode). A long-term notebook that suddenly reports no artifacts at all is
        # an observation problem, not an empty notebook.
        cards = studio_cards(require_items=True, what="pre-generation studio baseline")
        while any(re.search(r"正在生成|生成中|Generating", c) for c in cards) and time.time() < idle_deadline:
            time.sleep(20)
            cards = studio_cards(require_items=True, what="pre-generation studio baseline")
        cards_before = Counter(parse_card(c) for c in cards)
        baseline_at = time.time()
        duplicate_keys = sorted(k for k, n in cards_before.items() if n > 1)
        item.note(stage, {"cards": sum(cards_before.values()),
                          "distinct": len(cards_before),
                          "duplicate_title_keys": duplicate_keys[:5],
                          "baseline_at": dt.datetime.fromtimestamp(baseline_at).isoformat(timespec="seconds"),
                          "idle": not any(re.search(r"正在生成|生成中", c) for c in cards)})

        # 3) ensure the YouTube source is present (reuse it if a previous attempt already
        #    imported it, so a retry cannot duplicate the source or mismatch its identity)
        stage = "import-source"
        existing = [t for t in list_sources() if source_identity_ok(title, video_id, t)]
        if existing:
            item.imported_title = existing[0]
            item.note(stage, {"imported_title": item.imported_title, "reused": True})
        else:
            proc = run(["node", str(BROWSER / "nblm-add-youtube.cjs"), source_url, "--timeout-sec=180"], timeout=600)
            m = re.search(r"^ADDED: (.+)$", proc.stdout, re.M)
            if not m:
                raise StageError("source import produced no ADDED line", stage)
            item.imported_title = m.group(1).strip()
            if not source_identity_ok(title, video_id, item.imported_title):
                raise StageError(
                    f"imported source does not match the candidate: catalog={title!r} imported={item.imported_title!r}",
                    stage)
            item.note(stage, {"imported_title": item.imported_title, "reused": False,
                              "title_is_url_placeholder": bool(re.match(r"^https?://", item.imported_title, re.I))})

        # 4) isolate: only the new source stays selected (chat + generation dialogs)
        stage = "isolate-source"
        # Wait out the URL-placeholder window first (2026-09-27: the card can swap to its
        # real title DURING the minutes-long deselect loop, orphaning a video-id keep).
        # Then resolve against that fresh list. The catalog title rides along as a second
        # exact --keep-alias identity in case the swap lands exactly on it mid-run.
        settled = await_source_settled(title, video_id)
        keep = resolve_isolate_name(title, video_id, settled)
        isolate_args = ["node", str(BROWSER / "nblm-isolate-source.cjs"), keep]
        alias = title if keep != title else ""
        if alias:
            isolate_args.append(f"--keep-alias={alias}")
        run(isolate_args, timeout=600)
        item.note(stage, {"kept": keep, "keep_alias": alias, "imported_title": item.imported_title})

        # 5) content summary
        stage = "summary"
        prompt = (f"只基于当前唯一来源'{item.imported_title}'（{source_url}）完整转写，用中文简体按原演讲顺序完整写一份"
                  f"面向游戏设计师的详细内容总结：核心问题、案例与迭代、设计取舍、玩家影响、可迁移方法；"
                  f"不要逐字稿，不要补充外部事实。最后单独写\"来源边界：\"，说明来源未覆盖或无法确认的内容。")
        ask_single_source(item, prompt, "summary-raw.txt", stage)
        run([sys.executable, str(SPLITTER), str(item.dir / "summary-raw.txt"),
             str(item.dir / "summary.txt"), str(item.dir / "boundary.txt")])
        summary = (item.dir / "summary.txt").read_text(encoding="utf-8")
        boundary = (item.dir / "boundary.txt").read_text(encoding="utf-8")
        suspects = find_suspect_terms(summary, boundary)
        if suspects:
            # A keyword hit alone does not prove contamination (2026-09-20: the Darkest
            # Dungeon lecture itself uses Fallout 4 as an example). Ask the same isolated
            # single source for verbatim proof and decide on that evidence; only a denial
            # or an evasive answer fails the item. The probe answer stays in the local
            # item dir — the ledger note below records only the verdict, never the
            # private source text.
            probe = (f"只基于当前唯一来源'{item.imported_title}'回答：来源是否提到{'、'.join(suspects)}？"
                     f"如果提到，请引用来源中的原句（含该词）证明；如果没有提到，请明确回答\"来源未提到\"。"
                     f"不要补充外部事实。")
            probe_answer = ask_single_source(item, probe, "suspect-verify-raw.txt", stage,
                                             min_length=1)
            passed, reason = suspect_evidence_verdict(probe_answer, suspects)
            item.note("summary-suspect-verify", {"terms": suspects, "passed": passed,
                                                 "reason": reason, "answer_chars": len(probe_answer)})
            if not passed:
                raise StageError(f"summary suspect-term check failed: {reason} (terms={suspects})", stage)
        item.note(stage, {"summary_chars": len(summary), "boundary_chars": len(boundary)})

        # 5) three artifacts
        prompts = {
            "infographic": (f"用中文简体生成一张横向、详细的手绘笔记风格信息图，基于唯一来源《{item.imported_title}》讲座："
                            f"核心问题、案例与迭代、设计取舍、玩家影响与可迁移方法。所有文字必须使用中文简体。"),
            "mindmap": (f"用中文简体输出思维导图，围绕唯一来源《{item.imported_title}》讲座展开：核心问题、案例与迭代、"
                        f"设计取舍、玩家影响、可迁移方法。所有节点必须使用中文简体，层级不少于三级。"),
            "slides": (f"请基于唯一来源《{item.imported_title}》讲座，制作中文简体详细演示文稿：核心问题、案例与迭代、"
                       f"设计取舍、玩家影响、可迁移方法，以及来源未覆盖的边界。内容对应讲座原顺序，不补充外部事实。"),
        }
        stage = "generation"
        # re-assert isolation immediately before generating: the dialog snapshots the
        # selection when it opens, so this is the last safe moment to guarantee grounding
        run(["node", str(BROWSER / "nblm-isolate-source.cjs"), keep], timeout=600)
        for kind in ("infographic", "mindmap", "slides"):
            try:
                run(["node", str(BROWSER / "nblm-generate-artifact.cjs"), kind, prompts[kind], keep], timeout=900)
            except StageError as exc:
                # The deck feature can go from "available" to throttled inside one item
                # (observed 2026-09-15: the pre-claim gate said available at 12:29 and the
                # submission at 12:32 offered only the multi-hour queue). Re-probe so the
                # ledger and the run report name the throttle instead of an opaque command
                # failure — that is the signal that stops the rest of the day's batch.
                if kind == "slides" and re.search(r"no generate button|GEN_FAIL", str(exc)):
                    gate = run(["node", str(BROWSER / "nblm-deck-available.cjs")], timeout=360, check=False)
                    try:
                        # Local name matters: rebinding `state` here shadows the state
                        # DIRECTORY bound in main(), so the `fail`/`publish` calls that
                        # pass `--state-dir str(state)` would silently write the ledger
                        # somewhere else (observed 2026-09-29: two deck-throttle failures
                        # were printed but left the entries stuck in `generating`).
                        gate_state = json.loads(gate.stdout.strip().splitlines()[-1])
                    except Exception:  # noqa: BLE001 - classification is advisory
                        gate_state = {}
                    if "throttled" in str(gate_state.get("reason", "")):
                        item.note("deck-throttle", gate_state)
                        raise StageError("deck feature throttled mid-item: " + str(gate_state.get("reason")), "generation")
                raise
            item.note(f"generate-{kind}", {"submitted": True})
        for kind in ("infographic", "mindmap", "slides"):
            card_title, match_n = wait_for_card(ICON[kind], cards_before, timeout=card_timeout(),
                                                baseline_at=baseline_at,
                                                on_event=lambda name, detail, k=kind: item.note(f"{k}-{name}", detail))
            item.cards[kind] = card_title
            item.match_n[kind] = match_n
            item.note(f"ready-{kind}", {"card": card_title, "match_n": match_n})

        # 6) export real bytes
        stage = "export"
        files = {
            "infographic": item.artifacts_dir / "infographic.png",
            "mindmap": item.artifacts_dir / "mindmap.png",
            "slides": item.artifacts_dir / "slides.pptx",
        }
        run(["node", str(BROWSER / "nblm-export-image-artifact.cjs"), item.cards["infographic"], str(files["infographic"]),
               f"--match-n={item.match_n.get('infographic', 1)}"], timeout=1200)
        mindmap_proc = run(["node", str(BROWSER / "nblm-export-mindmap.cjs"), item.cards["mindmap"], str(files["mindmap"]), "2664",
                            f"--match-n={item.match_n.get('mindmap', 1)}"], timeout=1800)
        item.mindmap_verification = mindmap_verification(mindmap_proc.stdout)
        item.note("mindmap-verification", item.mindmap_verification)
        # The deck goes through the page-asset route first: the card's own download control
        # is a browser-process download navigation that, on this machine (2026-09-15),
        # stalled a few KB in on every attempt and then killed the browser. The viewer
        # download stays as the fallback for environments where the page route is blocked.
        deck_dir = item.dir / "deck"
        deck_route = "page-asset-capture"
        try:
            run(["node", str(BROWSER / "nblm-capture-deck.cjs"), item.cards["slides"], str(files["slides"]),
                 "--timeout-sec=300", f"--match-n={item.match_n.get('slides', 1)}"], timeout=1500)
        except StageError as exc:
            item.note("export-deck-capture", {"fell_back_to_viewer_download": True, "reason": str(exc)[:300]})
            deck_route = "viewer-download"
            run(["node", str(BROWSER / "nblm-export-deck.cjs"), item.cards["slides"], str(deck_dir), "--timeout-sec=300",
                 f"--match-n={item.match_n.get('slides', 1)}"], timeout=1500)
            downloaded = [p for p in deck_dir.glob("*.pptx") if not p.name.endswith(".crdownload")]
            if not downloaded:
                raise StageError("deck download produced no pptx", stage)
            shutil.copy(downloaded[0], files["slides"])
        for k, p in files.items():
            if not p.exists() or p.stat().st_size < 50000:
                raise StageError(f"{k} export looks empty: {p}", stage)
        sizes = {k: p.stat().st_size for k, p in files.items()}
        sizes["deck_route"] = deck_route
        item.note(stage, sizes)
        item.deck_route = deck_route

        # 7) upload + readback
        stage = "upload"
        storage_cfg = artifact_storage.load_storage_config(state)
        if storage_cfg["mode"] == "option1":
            try:
                uploaded = artifact_storage.upload_option1_artifacts(
                    files,
                    topic=topic,
                    artifacts_dir=item.artifacts_dir,
                    config=storage_cfg,
                    stamp_fn=stamp,
                )
            except artifact_storage.StorageError as exc:
                raise StageError(str(exc), stage) from exc
            for kind, info in uploaded.items():
                item.uploads[kind] = info
                item.note(f"upload-{kind}", info)
        else:
            contract = {"infographic": "infographic.png", "mindmap": "mindmap.png", "slides": "slides.pptx"}
            for kind, p in files.items():
                ts = stamp()
                staged = item.artifacts_dir / f"{ts}-{topic}-{contract[kind]}"
                shutil.copy(p, staged)
                url = picgo_upload(staged)
                check = verify_remote(url, staged)
                if not check["sha256_match"]:
                    raise StageError(f"{kind} remote readback mismatch: {check}", stage)
                item.uploads[kind] = {"url": url, "local": staged.name, "bytes": staged.stat().st_size, **check}
                item.note(f"upload-{kind}", item.uploads[kind])
                time.sleep(1)

        # 8) publish ready
        stage = "publish"
        upload_note = (
            "信息图与思维导图经 sharp 转 WebP 上传至 GitHub 分卷图床并回读 sha256；演示文稿 PPTX 上传至 Google Drive 公开文件夹并核验 MD5 与公开预览链接。"
            if storage_cfg["mode"] == "option1"
            else "三件均经 PicGo 上传并回读 sha256 校验。"
        )
        result = {
            "title": title,
            "topic": topic,
            "content_summary": summary,
            "boundary": "来源边界：\n" + boundary,
            "source": {"url": source_url, "label": f"YouTube · {title}"},
            "artifacts": {
                "infographic": {"label": "中文简体横向手绘信息图（详细）", **artifact_storage.artifact_fields_from_upload("infographic", item.uploads["infographic"])},
                "mind_map": {"label": "中文简体完整思维导图（查看器内全部展开）", **artifact_storage.artifact_fields_from_upload("mindmap", item.uploads["mindmap"]),
                             "expansion_verification": item.mindmap_verification},
                "slide_deck": {"label": "中文简体详细演示文稿（PPTX）", **artifact_storage.artifact_fields_from_upload("slides", item.uploads["slides"])},
            },
            "notebook_url": NOTEBOOK_URL,
            "export_note": ("信息图：CDP Fetch 流式取回 lh3 原始字节（asset-capture.cjs）；思维导图：viewer 内 Expand all nodes "
                            "+ DOM 核验（折叠 0、层级不少于三级、渲染稳定）后以 SVG 抽取渲染；演示文稿："
                            + ("页面网络栈取回原始 PPTX（nblm-capture-deck.cjs，浏览器的下载控件在本机不可靠）"
                               if item.deck_route == "page-asset-capture"
                               else "viewer ⋮ 下载 PPTX（页面资产路径不可用时的回退）")
                            + "。" + upload_note),
        }
        result_path = item.dir / "result.json"
        result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        proc = run([sys.executable, str(PRODUCER), "publish", "--catalog", str(CATALOG), "--inbox", str(INBOX),
                    "--state-dir", str(state), "--resource-id", args.resource_id,
                    "--generation-run-id", run_id, "--result-json", str(result_path)])
        ready_file = proc.stdout.strip().splitlines()[-1]
        item.note(stage, {"ready_file": ready_file})

        # 9) deliver to the remote inbox
        stage = "deliver"
        proc = run([str(PUBLISH_SH), "--resource-file", ready_file], timeout=600)
        item.note(stage, {"output": proc.stdout.strip()[-200:]})

        stage = "done"
        item.note(stage, {"ready": True})
        (item.dir / "report.json").write_text(json.dumps({
            "resource_id": args.resource_id, "title": title, "topic": topic, "stage": "done",
            "generation_run_id": run_id, "ready_file": ready_file, "uploads": item.uploads,
            "cards": item.cards, "log": item.log, "recorded_at": now(),
        }, ensure_ascii=False, indent=1), encoding="utf-8")
        print("ITEM_OK", args.resource_id, flush=True)
        return 0

    except Exception as exc:  # noqa: BLE001 - we must record the stage, not crash silently
        detail = str(exc)
        failing_stage = getattr(exc, "stage", None) or stage
        print(f"ITEM_FAIL stage={failing_stage}: {detail}", flush=True)
        if failing_stage == "deck-availability":
            # No claim was taken, so this is a run-level capacity block, not an item failure.
            (item.dir / "report.json").write_text(json.dumps({
                "resource_id": args.resource_id, "title": title, "topic": topic,
                "stage": failing_stage, "error": detail[:2000], "claim_consumed": False,
                "log": item.log, "recorded_at": now(),
            }, ensure_ascii=False, indent=1), encoding="utf-8")
            print("ITEM_BLOCKED_DECK", args.resource_id, flush=True)
            return 3
        if failing_stage == "studio-read" and not item.claim.get("generation_run_id"):
            # The browser channel could not even read the artifact list, so nothing about
            # this candidate was attempted. Stopping here keeps the daily claim for a run
            # where the panel is readable again (the 2026-09-17 batch burned a claim on
            # exactly this class of observation problem).
            (item.dir / "report.json").write_text(json.dumps({
                "resource_id": args.resource_id, "title": title, "topic": topic,
                "stage": failing_stage, "error": detail[:2000], "claim_consumed": False,
                "log": item.log, "recorded_at": now(),
            }, ensure_ascii=False, indent=1), encoding="utf-8")
            print("ITEM_BLOCKED_STUDIO", args.resource_id, flush=True)
            return 3
        if failing_stage == "chat-availability" and not item.claim.get("generation_run_id"):
            # The chat probe ran before the claim, so nothing was spent. A chat limit is
            # account-wide: every remaining item would hit the same wall, so this is a
            # run-level block, not one more failed resource (2026-12-11 label fix).
            (item.dir / "report.json").write_text(json.dumps({
                "resource_id": args.resource_id, "title": title, "topic": topic,
                "stage": failing_stage, "error": detail[:2000], "claim_consumed": False,
                "log": item.log, "recorded_at": now(),
            }, ensure_ascii=False, indent=1), encoding="utf-8")
            print("ITEM_BLOCKED_CHAT", args.resource_id, flush=True)
            return 3
        run_id = item.claim.get("generation_run_id")
        if run_id:
            run([sys.executable, str(PRODUCER), "fail", "--catalog", str(CATALOG), "--state-dir", str(state),
                 "--resource-id", args.resource_id, "--generation-run-id", run_id,
                 "--reason", f"{failing_stage}: {detail[:600]}"], check=False)
        (item.dir / "report.json").write_text(json.dumps({
            "resource_id": args.resource_id, "title": title, "topic": topic, "stage": failing_stage,
            "error": detail[:2000], "log": item.log, "recorded_at": now(),
        }, ensure_ascii=False, indent=1), encoding="utf-8")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
