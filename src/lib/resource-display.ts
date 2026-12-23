import { defaultLocale, localize, type Locale } from '../i18n/ui';
import type { Catalog, ExternalSignal, LocalizedText } from './catalog/validate';

type AccessVersion = Catalog['resources'][number]['accessVersions'][number];
type Source = Catalog['sources'][number];

const mediaLabels: Record<Locale, Record<Catalog['resources'][number]['mediaType'], string>> = {
  'zh-CN': {
    article: '文章',
    book: '书籍',
    course: '课程',
    paper: '论文',
    podcast: '播客',
    talk: '演讲',
    video: '视频',
    website: '网站',
  },
  en: { article: 'Article', book: 'Book', course: 'Course', paper: 'Paper', podcast: 'Podcast', talk: 'Talk', video: 'Video', website: 'Website' },
};

const accessLabels: Record<Locale, Record<AccessVersion['accessModel'], string>> = {
  'zh-CN': {
    free: '免费',
    paid: '付费',
    subscription: '订阅',
  },
  en: { free: 'Free', paid: 'Paid', subscription: 'Subscription' },
};

const versionRelationLabels: Record<Locale, Record<AccessVersion['versionRelation'], string>> = {
  'zh-CN': {
    original: '原版',
    official: '官方译制',
    community: '社区译制',
  },
  en: { original: 'Original', official: 'Official translation', community: 'Community translation' },
};

const presentationModeLabels: Record<Locale, Record<AccessVersion['presentationMode'], string>> = {
  'zh-CN': {
    original: '原文',
    translated: '译文',
    bilingual: '双语',
    subtitled: '字幕',
    dubbed: '配音',
  },
  en: { original: 'Original', translated: 'Translated', bilingual: 'Bilingual', subtitled: 'Subtitled', dubbed: 'Dubbed' },
};

const sourceKindLabels: Record<Locale, Record<Source['kind'], string>> = {
  'zh-CN': {
    creator: '创作者',
    channel: '频道',
    organization: '机构',
    publisher: '出版方',
    website: '网站',
  },
  en: { creator: 'Creator', channel: 'Channel', organization: 'Organization', publisher: 'Publisher', website: 'Website' },
};

const languageLabels: Record<Locale, Record<string, string>> = {
  'zh-CN': {
    'zh-Hans': '中文',
    en: '英文',
    ja: '日文',
  },
  en: { 'zh-Hans': 'Chinese', en: 'English', ja: 'Japanese' },
};

export const externalObservationCopy = {
  directoryNote: '按目录顺序列出。第三方来源只作为旁证记录，并标明具体旁证对象；不用于评分、排序或推荐。',
  disclosure: '查看访问版本与外部旁证',
  sectionTitle: '外部旁证',
  sourceNote: '以下记录会标明具体旁证对象（如视频简介首段、文章摘要或公开指标）；不等同于原始内容，也不构成本站评价、评分或排序。',
} as const;

export function formatMediaType(mediaType: Catalog['resources'][number]['mediaType'], locale: Locale = defaultLocale) {
  return mediaLabels[locale][mediaType];
}

export const languageFormatter = (locale: Locale) => (language: string) =>
  languageLabels[locale][language] ?? language;

export const formatLanguage = languageFormatter(defaultLocale);

export function formatSourceKind(kind: Source['kind'], locale: Locale = defaultLocale) {
  return sourceKindLabels[locale][kind];
}

export function formatAccessModel(accessModel: AccessVersion['accessModel'], locale: Locale = defaultLocale) {
  return accessLabels[locale][accessModel];
}

export function formatVersionRelation(versionRelation: AccessVersion['versionRelation'], locale: Locale = defaultLocale) {
  return versionRelationLabels[locale][versionRelation];
}

export function formatPresentationMode(presentationMode: AccessVersion['presentationMode'], locale: Locale = defaultLocale) {
  return presentationModeLabels[locale][presentationMode];
}

export function getResourceRelevanceDisplay(
  summary: string,
  whyRelevant?: string,
): Readonly<{ text: string | undefined; label: string | undefined }> {
  if (!whyRelevant?.trim()) {
    return {
      text: undefined,
      label: undefined,
    };
  }

  if (summary.trim() === whyRelevant.trim()) {
    return {
      text: summary.trim(),
      label: '来自来源页面的描述',
    };
  }

  return {
    text: whyRelevant,
    label: undefined,
  };
}

export function formatAccessVersion(
  version: Pick<AccessVersion, 'language' | 'accessModel' | 'versionRelation' | 'presentationMode' | 'checkedAt'>,
  locale: Locale = defaultLocale,
) {
  return `${version.language} · ${accessLabels[locale][version.accessModel]} · ${versionRelationLabels[locale][version.versionRelation]} · ${presentationModeLabels[locale][version.presentationMode]} · ${locale === 'en' ? 'Checked' : '检查于'} ${version.checkedAt}`;
}

export function formatRegionRestriction(restriction: { regions: string[]; note: LocalizedText }, locale: Locale = defaultLocale) {
  if (locale === 'en') return `Regions: ${restriction.regions.join(', ')} · ${restriction.note.en ? '' : 'Chinese note · '}${localize(restriction.note, locale)}`;
  return `地区：${restriction.regions.join('、')} · ${restriction.note['zh-CN']}`;
}

export function formatExternalSignal(signal: Omit<ExternalSignal, 'url'>) {
  const sampleSize = signal.sampleSize ? ` · 样本：${signal.sampleSize}` : '';
  return `${signal.provider} · ${signal.label}：${signal.value}${sampleSize} · 观察于 ${signal.observedAt}`;
}


// These catalog names retain their original script even in the English field.
// Give readers a Latin-script label in controls and preserve the source name on its page.
const sourceLabels: Record<string, string> = {
  'g-bits-games': 'G-bits Games',
  'masahiro-sakurai-on-creating-games': 'Masahiro Sakurai on Creating Games (Japanese)',
  'tencent-games-academy': 'Tencent Games Academy',
};

export function sourceLabel(source: Pick<Source, 'id' | 'name'>, locale: Locale = defaultLocale) {
  const name = localize(source.name, locale);
  return locale === 'en' && /\p{Script=Han}/u.test(name) ? sourceLabels[source.id] ?? name : name;
}

export const englishObservationCopy = {
  directoryNote: 'Resources appear in catalog order. Third-party observations provide context and do not affect the order.',
  disclosure: 'Versions and external observations',
  sectionTitle: 'External observations',
  sourceNote: 'Each record identifies what the source observed, such as a public count or an excerpt from a description. These records carry no rating.',
};

const signalLabels: Record<string, string> = {
  '二手专题摘要（非视频正文）': 'Secondary summary (separate from the video)',
  '视频简介首段（原文摘录，非字幕正文）': 'Opening excerpt from the video description (separate from the captions)',
  '文章摘要（非视频正文）': 'Article summary (separate from the video)',
};

export function observationLabel(label: string, locale: Locale) {
  return locale === 'en' ? signalLabels[label] ?? label : label;
}
