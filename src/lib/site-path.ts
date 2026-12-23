import { defaultLocale, type Locale } from '../i18n/ui';

export function joinBase(base: string, path = ''): string {
  const basePath = base.endsWith('/') ? base.slice(0, -1) : base;
  const relativePath = path.startsWith('/') ? path.slice(1) : path;

  return `${basePath}/${relativePath}`;
}

export function sitePath(path = '', locale: Locale = defaultLocale): string {
  return joinBase(import.meta.env.BASE_URL, locale === 'en' ? joinBase('en', path) : path);
}

// Astro.url includes the Pages project prefix. Strip only complete path segments.
export function switchLocalePath(pathname: string, locale: Locale, base = import.meta.env.BASE_URL): string {
  const prefix = joinBase(base);
  const relative = pathname.startsWith(prefix) ? pathname.slice(prefix.length) : pathname.replace(/^\//, '');
  const route = relative.replace(/^en(?:\/|$)/, '');
  return joinBase(prefix, locale === 'en' ? joinBase('en', route) : route);
}

export const pathsFor = (locale: Locale) => (route = '') => sitePath(route, locale);
