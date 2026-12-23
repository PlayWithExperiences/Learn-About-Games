import { expect, it } from 'vitest';
import records from '../../src/data/study-materials.json';
import { indexStudyMaterials, studyMaterials, type StudyEntry } from '../../src/lib/study-materials';

const example = records[0];
const source = 'https://www.youtube.com/watch?v=' + example.video;
const catalog = [{ id: example.resource, canonicalUrl: 'https://example.com', accessVersions: [{url: source}] }];

it('joins alternate video versions and only emits pinned links', () => {
  const result = indexStudyMaterials([example], catalog).get(example.resource);
  expect(result?.video).toBe(source);
  expect(studyMaterials.size).toBe(records.length);
  const seen = new Set<string>();
  for (const [id, row] of studyMaterials) {
    expect(id).toBeTruthy();
    expect([3,4]).toContain(row.files.length);
    for (const { href } of row.files) {
      expect(href).toMatch(
        /^(?:https:\/\/raw\.githubusercontent\.com\/Medill-East\/(?:IMGStorage|LAG-Images-\d{2,})\/[0-9a-f]{40}\/[\w-]+\.(?:png|webp|pptx|pdf)|https:\/\/drive\.google\.com\/file\/d\/[A-Za-z0-9_-]{15,80}\/view)$/,
      );
      expect(seen.has(href)).toBe(false);
      seen.add(href);
    }
  }
});

it('supports Option 1 sharded WebP image repos paired with Google Drive slide links', () => {
  const option1: StudyEntry = {
    resource: example.resource,
    video: example.video,
    revision: '1'.repeat(40),
    image_repo: 'LAG-Images-01',
    infographic: '20261224080102-systems-infographic.webp',
    mind_map: '20261224080103-systems-mindmap.webp',
    slide_deck: 'gdrive:1AbCdEfGhIjKlMnOpQrStUvWxYz012345',
  };
  const row = indexStudyMaterials([option1], catalog).get(example.resource);
  expect(row?.files).toEqual([
    { label: '信息图', href: `https://raw.githubusercontent.com/Medill-East/LAG-Images-01/${'1'.repeat(40)}/20261224080102-systems-infographic.webp` },
    { label: '思维导图', href: `https://raw.githubusercontent.com/Medill-East/LAG-Images-01/${'1'.repeat(40)}/20261224080103-systems-mindmap.webp` },
    { label: '幻灯片 PPTX', href: 'https://drive.google.com/file/d/1AbCdEfGhIjKlMnOpQrStUvWxYz012345/view' },
  ]);
});

it('rejects unmapped sources, duplicate records, unsupported fields and arbitrary destinations', () => {
  expect(() => indexStudyMaterials([example], [])).toThrow();
  expect(() => indexStudyMaterials([example, example], catalog)).toThrow();
  for (const change of [
    { video: 'abcdefghijk' }, { revision: 'master' }, { infographic: 'https://example.com/a.png' },
    { mind_map: example.infographic }, { slide_deck: '../other.pptx' }, { slide_pdf: 'paper.exe' },
    { image_repo: 'OtherRepo' }, { image_repo: 'LAG-Images-01', slide_deck: '20261224080104-slides.pptx' },
    { image_repo: 'LAG-Images-01', slide_deck: 'gdrive:short' },
    { image_repo: 'LAG-Images-01', slide_deck: 'gdrive:1AbCdEfGhIjKlMnOpQrStUvWxYz012345', slide_pdf: '20261224080105.pdf' },
    { notes: 'not an allowed field' }
  ]) expect(() => indexStudyMaterials([{ ...example, ...change }], catalog)).toThrow();
});
