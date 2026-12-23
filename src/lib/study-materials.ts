import entries from '../data/study-materials.json';
import resources from '../data/resources.json';

// Supplemental materials do not change the language or access terms of a talk.
export type StudyEntry = {
  resource: string;
  video: string;
  revision: string;
  image_repo?: string;
  infographic: string;
  mind_map: string;
  slide_deck: string;
  slide_pdf?: string;
};

type Work = { id: string; canonicalUrl: string; accessVersions: { url: string }[] };
const fields = new Set(['resource', 'video', 'revision', 'image_repo', 'infographic', 'mind_map', 'slide_deck', 'slide_pdf']);
const imageRepoRe = /^LAG-Images-\d{2,}$/;
const image = /^[0-9]{12,18}(?:-[A-Za-z0-9_-]+)?\.(?:png|webp)$/;
const deck = /^[0-9]{12,18}(?:-[A-Za-z0-9_-]+)?\.pptx$/;
const driveDeck = /^gdrive:([A-Za-z0-9_-]{15,80})$/;
const pdf = /^[0-9]{12,18}(?:-[A-Za-z0-9_-]+)?\.pdf$/;

export function indexStudyMaterials(records: StudyEntry[], works: Work[]) {
  const catalog = new Map(works.map((work) => [work.id, work]));
  const result = new Map<string, { video: string; files: { label: string; href: string }[] }>();
  const videos = new Set<string>();
  const names = new Set<string>();
  for (const row of records) {
    const work = catalog.get(row.resource);
    const video = `https://www.youtube.com/watch?v=${row.video}`;
    if (!work || !/^[A-Za-z0-9_-]{11}$/.test(row.video) ||
        (video !== work.canonicalUrl && !work.accessVersions.some((v) => v.url === video)) ||
        result.has(row.resource) || videos.has(row.video)) {
      throw new Error(`Study materials must match one catalog video: ${row.resource}`);
    }
    const imageRepo = row.image_repo ?? 'IMGStorage';
    const isSharded = row.image_repo !== undefined;
    const driveMatch = typeof row.slide_deck === 'string' ? driveDeck.exec(row.slide_deck) : null;
    const deckOk = isSharded
      ? Boolean(driveMatch)
      : (typeof row.slide_deck === 'string' && (deck.test(row.slide_deck) || Boolean(driveMatch)));
    if (Object.entries(row).some(([k, v]) => !fields.has(k) || typeof v !== 'string') ||
        (isSharded && !imageRepoRe.test(row.image_repo!)) ||
        !/^[a-f0-9]{40}$/.test(row.revision) || !image.test(row.infographic) || !image.test(row.mind_map) ||
        !deckOk || (row.slide_pdf !== undefined && (isSharded || !pdf.test(row.slide_pdf)))) {
      throw new Error(`Invalid study material: ${row.resource}`);
    }
    function githubAsset(label: string, repo: string, name: string) {
      const key = `${repo}:${name}`;
      if (names.has(key)) throw new Error(`Duplicate study file: ${key}`);
      names.add(key);
      return { label, href: `https://raw.githubusercontent.com/Medill-East/${repo}/${row.revision}/${name}` };
    }
    function deckAsset(label: string, value: string) {
      if (driveMatch) {
        const key = value;
        if (names.has(key)) throw new Error(`Duplicate study file: ${key}`);
        names.add(key);
        return { label, href: `https://drive.google.com/file/d/${driveMatch[1]}/view` };
      }
      return githubAsset(label, 'IMGStorage', value);
    }
    const files = [
      githubAsset('信息图', imageRepo, row.infographic),
      githubAsset('思维导图', imageRepo, row.mind_map),
      deckAsset('幻灯片 PPTX', row.slide_deck),
    ];
    if (row.slide_pdf) files.push(githubAsset('PDF', 'IMGStorage', row.slide_pdf));
    videos.add(row.video);
    result.set(row.resource, { video, files });
  }
  return result;
}

export const studyMaterials = indexStudyMaterials(entries, resources);
