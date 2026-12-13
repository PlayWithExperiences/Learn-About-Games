import { expect, it } from 'vitest';
import records from '../../src/data/study-materials.json';
import { indexStudyMaterials, studyMaterials } from '../../src/lib/study-materials';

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
      expect(href).toMatch(/^https:\/\/raw\.githubusercontent\.com\/Medill-East\/IMGStorage\/[0-9a-f]{40}\/[\w-]+\.(?:png|pptx|pdf)$/);
      expect(seen.has(href)).toBe(false);
      seen.add(href);
    }
  }
});

it('rejects unmapped sources, duplicate records, unsupported fields and arbitrary destinations', () => {
  expect(() => indexStudyMaterials([example], [])).toThrow();
  expect(() => indexStudyMaterials([example, example], catalog)).toThrow();
  for (const change of [
    { video: 'abcdefghijk' }, { revision: 'master' }, { infographic: 'https://example.com/a.png' },
    { mind_map: example.infographic }, { slide_deck: '../other.pptx' }, { slide_pdf: 'paper.exe' },
    { notes: 'not an allowed field' }
  ]) expect(() => indexStudyMaterials([{ ...example, ...change }], catalog)).toThrow();
});
