import type { Catalog, LocalizedText } from '../lib/catalog/validate';
import { localize, type Locale } from './ui';

// Short English navigation labels for records with missing or mixed-script
// names. The details keep the supplied catalog name, including edition notes.
const nodeLabels: Record<string, string> = {
  minecraft: 'Minecraft (early public version)',
  'simulation-self-authored-goals': 'Simulation feedback and player-defined goals',
  'online-world-crafting-economy': 'Crafting and player economies in persistent worlds',
  'run-deck-construction': 'Building a deck during a run',
  'wuxia-qinggong-traversal': 'Qinggong movement in wuxia games',
  'elemental-party-combinations': 'Character switching and elemental reactions',
  'rpg-environment-and-role-choice': 'Rules, environment and role choice',
  buildcraft: 'BuildCraft (Minecraft mod)',
  'amplitude-2003': 'Amplitude (PS2 original)',
  'dota-eul': 'DotA (early Eul map)',
  'counter-strike-mod': 'Counter-Strike (early mod)',
  'team-fortress-quake': 'Team Fortress (Quake mod)',
  'virtua-fighter': 'Virtua Fighter (arcade)',
  'virtua-fighter-2': 'Virtua Fighter 2 (arcade)',
  'virtua-fighter-4': 'Virtua Fighter 4 (arcade)',
  tekken: 'Tekken (arcade original)',
  'tekken-8': 'Tekken 8',
  'street-fighter-6': 'Street Fighter 6',
  'virtua-racing': 'Virtua Racing (arcade)',
  'daytona-usa': 'Daytona USA (arcade)',
  'dark-souls': 'Dark Souls (console original)',
  'metroid-prime-jp': 'Metroid Prime (GameCube, Japan)',
  'tetris-game-boy': 'Tetris (Game Boy)',
  'snake-nokia': 'Snake (Nokia)',
  'angry-birds': 'Angry Birds (original)',
  'fruit-ninja': 'Fruit Ninja (iPhone)',
  'fruit-ninja-hd-2012': 'Fruit Ninja HD (2012 version)',
  'monument-valley': 'Monument Valley (iOS original)',
  ingress: 'Ingress (early version)',
  'pokemon-go': 'Pokémon GO (initial regions)',
  gujian: 'Gu Jian Qi Tan',
  gujian3: 'Gu Jian Qi Tan 3 (Steam)',
  'dyson-sphere-program': 'Dyson Sphere Program (early version)',
  'slay-the-spire-2-ea': 'Slay the Spire 2 (early access)',
  'ensemble-performance': 'From solo instruments to ensemble play',
  'three-dimensional-goal-guidance': 'Clear goals in 3D space',
  'curiosity-in-changing-world': 'Curiosity in a changing world',
  'shared-touch-play': 'Multiplayer input on a shared touchscreen',
  'driving-data-feedback': 'Comparing practice runs with driving data',
  'cooperative-run-deckbuilding': 'Cooperative deckbuilding during a run',
  'dungeons-and-dragons-1974': 'Dungeons & Dragons (tabletop original)',
  'magic-the-gathering': 'Magic: The Gathering (physical cards)',
  dominion: 'Dominion (first tabletop edition)',
  'mud-1978-prototype': 'MUD (1978 prototype)',
  'mud-bcpl': 'MUD (BCPL phase)',
  lineage: 'Lineage',
};

const tagLabels: Record<string, string> = {
  'simulation-history': 'Simulation and player-defined goals',
  'social-worlds-history': 'Persistent online worlds',
  'puzzle-history': 'Rules and spatial puzzles',
  'physical-play-history': 'Sports and physical input',
  'card-history': 'Cards and deckbuilding',
  'fighting-history': 'Fighting and competition',
  'music-history': 'Music and performance',
  'turn-based-strategy-history': 'Turn-based strategy',
  'battle-royale-history': 'Competitive multiplayer survival',
  'moba-history': 'Team-based hero battles',
  'chinese-language-development': 'Chinese-language game development',
};

const lensLabels: Record<string, string> = {
  'simulation-history': 'Simulation and player goals',
  'online-worlds': 'Approaches to online worlds',
  'deckbuilding-history': 'Cards and run structure',
  'music-performance-history': 'Music and ensemble performance',
  'physical-input-history': 'Sports, input and practice feedback',
};

type Named = { id: string; name: LocalizedText };

export function atlasNodeLabel(node: Named, locale: Locale) {
  const name = localize(node.name, locale);
  return locale === 'en' && (!node.name.en || /\p{Script=Han}/u.test(name))
    ? nodeLabels[node.id] ?? name
    : name;
}

export function atlasTagLabel(tag: Named, locale: Locale) {
  return locale === 'en' && !tag.name.en ? tagLabels[tag.id] ?? tag.name['zh-CN'] : localize(tag.name, locale);
}

export function lensLabel(theme: Catalog['atlasThemes'][number], locale: Locale) {
  return locale === 'en' && !theme.title.en ? lensLabels[theme.id] ?? theme.title['zh-CN'] : localize(theme.title, locale);
}

export const relationTypes = {
  'direct-influence': 'Direct influence',
  'derived-variant': 'Derived variant',
  fusion: 'Structural fusion',
  revival: 'Revival',
  'parallel-origin': 'Parallel origins',
  'structural-similarity': 'Mechanical comparison',
  'prototype-to-product': 'Prototype to product',
  'commercialized-as': 'Commercial adaptation',
  'design-response': 'Design response',
  disputed: 'Disputed link',
} satisfies Record<Catalog['atlasRelations'][number]['type'], string>;

export const evidenceStatuses = {
  confirmed: 'Directly supported',
  credible: 'Historical synthesis',
  inferred: 'Inference',
  disputed: 'Disputed',
} satisfies Record<Catalog['atlasRelations'][number]['status'], string>;

export const historyKinds = {
  game: 'Game',
  'tabletop-game': 'Tabletop game',
  innovation: 'Innovation',
  category: 'Category formation',
  'experimental-apparatus': 'Experimental apparatus',
  'experimental-program': 'Experimental program',
  'system-prototype': 'System prototype',
  'commercial-hardware': 'Commercial hardware',
} satisfies Record<Catalog['atlasNodes'][number]['kind'], string>;
