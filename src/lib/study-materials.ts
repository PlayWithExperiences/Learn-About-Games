import entries from '../data/study-materials.json';
import resources from '../data/resources.json';

// Supplemental materials do not change the language or access terms of a talk.
export type StudyEntry = {
  resource: string;
  video: string;
  revision: string;
  infographic: string;
  mind_map: string;
  slide_deck: string;
  slide_pdf?: string;
};

type Work = { id: string; canonicalUrl: string; accessVersions: { url: string }[] };
const fields = new Set(['resource', 'video', 'revision', 'infographic', 'mind_map', 'slide_deck', 'slide_pdf']);
const image = /^[0-9]{12,18}(?:-[A-Za-z0-9_-]+)?\.png$/;
const deck = /^[0-9]{12,18}(?:-[A-Za-z0-9_-]+)?\.pptx$/;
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
    if (Object.entries(row).some(([k, v]) => !fields.has(k) || typeof v !== 'string') ||
        !/^[a-f0-9]{40}$/.test(row.revision) || !image.test(row.infographic) || !image.test(row.mind_map) ||
        !deck.test(row.slide_deck) || (row.slide_pdf !== undefined && !pdf.test(row.slide_pdf))) {
      throw new Error(`Invalid study material: ${row.resource}`);
    }
    function asset(label: string, name: string) {
      if (names.has(name)) throw new Error(`Duplicate study file: ${name}`);
      names.add(name);
      return { label, href: `https://raw.githubusercontent.com/Medill-East/IMGStorage/${row.revision}/${name}` };
    }
    const files = [
      asset('信息图', row.infographic),
      asset('思维导图', row.mind_map),
      asset('幻灯片 PPTX', row.slide_deck),
    ];
    if (row.slide_pdf) files.push(asset('PDF', row.slide_pdf));
    videos.add(row.video);
    result.set(row.resource, { video, files });
  }
  return result;
}

export const studyMaterials = indexStudyMaterials(entries, resources);
