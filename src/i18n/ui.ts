import type { LocalizedText } from '../lib/catalog/validate';

export type Locale = 'zh-CN' | 'en';
export const defaultLocale: Locale = 'zh-CN';

export function localize(value: LocalizedText, locale: Locale = defaultLocale): string {
  return value[locale] ?? value['zh-CN'];
}

export function documentLocale(): Locale {
  return document.documentElement.lang === 'en' ? 'en' : defaultLocale;
}

export const ui = {
  'zh-CN': {
    productName: 'Learn About Games',
    exploreMap: '探索能力地图',
    locateYourself: '定位自己',
    moveForward: '继续前进',
    resources: '资源',
    atlas: '游戏创新图谱',
    roadmap: '路线图',
    expertiseMap: '能力地图',
    careerLenses: '职业方向',
    learningResources: '成长资源',
    innovationAtlas: '创新变迁',
    about: '关于本项目',
    programs: '院校与申请 ↗',
    description: '一张公开、可修订的游戏知识与能力地图。',
    skip: '跳到主要内容',
    home: 'Learn About Games 首页',
    navigation: '主导航',
    language: '语言',
    theme: '外观',
    system: '系统',
    light: '浅色',
    dark: '深色',
    themeNote: '启用 JavaScript 后可以保存外观偏好。',
    footer: '一张公开、可修订的参考地图。参考不是标准。',
    readme: '项目说明',
    breadcrumb: '面包屑',
  },
  en: {
    productName: 'Learn About Games',
    exploreMap: 'Explore the capability map',
    locateYourself: 'Locate yourself',
    moveForward: 'Move forward',
    resources: 'Resources',
    atlas: 'Game Innovation Atlas',
    roadmap: 'Roadmap',
    expertiseMap: 'Capability Map',
    careerLenses: 'Career Lenses',
    learningResources: 'Learning Resources',
    innovationAtlas: 'Innovation Atlas',
    about: 'About',
    programs: 'Programs & admissions (Chinese) ↗',
    description: 'Explore an open map of game design knowledge, practical capabilities and learning resources.',
    skip: 'Skip to main content',
    home: 'Learn About Games home',
    navigation: 'Main navigation',
    language: 'Language',
    theme: 'Theme',
    system: 'System',
    light: 'Light',
    dark: 'Dark',
    themeNote: 'Enable JavaScript to save your theme.',
    footer: 'An open map for exploration. Choose your own route.',
    readme: 'Project README',
    breadcrumb: 'Breadcrumb',
  },
} as const;

export const textFor = (locale: Locale) => (value?: LocalizedText) =>
  value ? localize(value, locale) : '';
