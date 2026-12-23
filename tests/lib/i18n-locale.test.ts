import { describe, expect, it } from 'vitest';

import { switchLocalePath } from '../../src/lib/site-path';
import { localize, ui } from '../../src/i18n/ui';
import { atlasNodeLabel, atlasTagLabel, lensLabel } from '../../src/i18n/atlas';
import atlasNodes from '../../src/data/atlas-nodes.json' with { type: 'json' };
import atlasTags from '../../src/data/atlas-tags.json' with { type: 'json' };
import atlasThemes from '../../src/data/atlas-themes.json' with { type: 'json' };

describe('switchLocalePath', () => {
  const base = '/Learn-About-Games/';

  it('switches root between zh-CN and en', () => {
    expect(switchLocalePath('/Learn-About-Games/', 'en', base)).toBe('/Learn-About-Games/en/');
    expect(switchLocalePath('/Learn-About-Games/en/', 'zh-CN', base)).toBe('/Learn-About-Games/');
    expect(switchLocalePath('/Learn-About-Games/en/', 'en', base)).toBe('/Learn-About-Games/en/');
  });

  it('switches nested routes cleanly without stripping partial prefixes', () => {
    expect(switchLocalePath('/Learn-About-Games/map/', 'en', base)).toBe('/Learn-About-Games/en/map/');
    expect(switchLocalePath('/Learn-About-Games/en/map/', 'zh-CN', base)).toBe('/Learn-About-Games/map/');
    expect(
      switchLocalePath('/Learn-About-Games/capabilities/experience-framing/', 'en', base),
    ).toBe('/Learn-About-Games/en/capabilities/experience-framing/');
    expect(
      switchLocalePath('/Learn-About-Games/en/atlas/network/', 'zh-CN', base),
    ).toBe('/Learn-About-Games/atlas/network/');
    expect(
      switchLocalePath('/Learn-About-Games/environment/', 'en', base),
    ).toBe('/Learn-About-Games/en/environment/');
  });
});

describe('English localization dictionaries and atlas labels', () => {
  it('provides matching keys for zh-CN and en UI strings', () => {
    expect(Object.keys(ui.en).sort()).toEqual(Object.keys(ui['zh-CN']).sort());
    expect(localize({ 'zh-CN': '中文', en: 'English' }, 'en')).toBe('English');
    expect(localize({ 'zh-CN': '仅中文' }, 'en')).toBe('仅中文');
  });

  it('renders Han-free English navigation labels for all atlas nodes, tags, and lenses', () => {
    for (const node of atlasNodes) {
      const label = atlasNodeLabel(node, 'en');
      expect(label.trim().length, node.id).toBeGreaterThan(0);
      expect(/\p{Script=Han}/u.test(label), `${node.id}: ${label}`).toBe(false);
    }
    for (const tag of atlasTags) {
      const label = atlasTagLabel(tag, 'en');
      expect(label.trim().length, tag.id).toBeGreaterThan(0);
      expect(/\p{Script=Han}/u.test(label), `${tag.id}: ${label}`).toBe(false);
    }
    for (const theme of atlasThemes) {
      const label = lensLabel(theme as never, 'en');
      expect(label.trim().length, theme.id).toBeGreaterThan(0);
      expect(/\p{Script=Han}/u.test(label), `${theme.id}: ${label}`).toBe(false);
    }
  });
});
