import type { Locale } from "../i18n/ui";
import type { Catalog } from "./catalog/validate";

export const historyEras = [
  { start: 1950, end: 1969, label: "1950–60s", title: "实验与显示", english: "Experiments and displays" },
  { start: 1970, end: 1979, label: "1970s", title: "走出实验室", english: "Beyond the lab" },
  { start: 1980, end: 1989, label: "1980s", title: "规则与类型分化", english: "Rules and genres" },
  { start: 1990, end: 1999, label: "1990s", title: "空间与系统扩展", english: "Spaces and systems" },
  { start: 2000, end: 2009, label: "2000s", title: "联网与跨界", english: "Networks and crossovers" },
  { start: 2010, end: 2019, label: "2010s", title: "重组与独立表达", english: "Remixing and indie games" },
  { start: 2020, end: 2029, label: "2020s", title: "持续演变", english: "Ongoing change" },
];

// Editorial reading territories, not mutually exclusive historical genres.
// One home per entity prevents duplication; tags and edges preserve crossings.
export const historyTracks = [
  {
    id: "origins",
    title: "媒介与实验",
    subtitle: "从实验设备到家用系统",
    english: { title: "Media and experiments", subtitle: "From lab hardware to home systems" },
    tags: ["early-electronic-games-lens"],
  },
  {
    id: "platform",
    title: "动作与平台",
    subtitle: "跳跃、移动与关卡",
    english: { title: "Action and platforms", subtitle: "Jumping, movement and levels" },
    tags: ["platform-jumping-lens"],
  },
  {
    id: "exploration",
    title: "探索与开放空间",
    subtitle: "能力解锁、连接与自由路线",
    english: { title: "Exploration and open spaces", subtitle: "Abilities, connections and routes" },
    tags: ["metroidvania-lens", "open-world-lineage", "zelda-lineage"],
  },
  {
    id: "adventure",
    title: "叙事与解谜",
    subtitle: "文本、图形与空间规则",
    english: { title: "Stories and puzzles", subtitle: "Text, images and spatial rules" },
    tags: ["parser-graphical-adventure-lens", "puzzle-history"],
  },
  {
    id: "rpg",
    title: "角色与单局循环",
    subtitle: "成长、风险与重新开始",
    english: { title: "Roles and runs", subtitle: "Progress, risk and starting over" },
    tags: ["roguelike-lens", "role-playing-lineage", "rpg-progression"],
  },
  {
    id: "fps",
    title: "射击与第一人称",
    subtitle: "视角、对抗与沉浸",
    english: { title: "Shooters and first-person games", subtitle: "Viewpoint, combat and immersion" },
    tags: ["first-person-shooter-lens", "battle-royale-history"],
  },
  {
    id: "strategy",
    title: "策略与团队对抗",
    subtitle: "回合规划、实时调度与英雄对抗",
    english: { title: "Strategy and team play", subtitle: "Turns, real-time control and heroes" },
    tags: ["real-time-strategy-lens", "turn-based-strategy-history", "moba-history"],
  },
  {
    id: "simulation",
    title: "模拟与建造",
    subtitle: "自定目标、资源与生产",
    english: { title: "Simulation and building", subtitle: "Goals, resources and production" },
    tags: ["simulation-history"],
  },
  { id: "online", title: "在线世界", subtitle: "持续世界、制作与玩家社会",
    english: { title: "Online worlds", subtitle: "Persistence, crafting and communities" }, tags: ["social-worlds-history"] },
  { id: "cards", title: "卡牌与单局构筑", subtitle: "规则组合、风险与重新开始",
    english: { title: "Cards and deckbuilding", subtitle: "Combinations, risk and restarts" }, tags: ["card-history"] },
  { id: "fighting", title: "格斗与对人竞技", subtitle: "角色差异、必杀技与连击",
    english: { title: "Fighting and competition", subtitle: "Move sets, specials and combos" }, tags: ["fighting-history"] },
  { id: "music", title: "音乐与表演", subtitle: "节奏与共同表演",
    english: { title: "Music and performance", subtitle: "Rhythm and ensemble play" }, tags: ["music-history"] },
  {
    id: "physical",
    title: "体育与身体输入",
    subtitle: "运动规则与体感控制",
    english: { title: "Sports and physical input", subtitle: "Sports rules and motion controls" },
    tags: ["physical-play-history"],
  },
];

export function trackFor(
  node: Pick<Catalog["atlasNodes"][number], "id" | "tags">,
): string {
  if (node.tags.includes("card-history")) return "cards";
  // Hybrids appear once in the area best suited to their reading context.
  if (node.id === "dead-cells" || node.id === "spelunky") return "rpg";
  return (
    historyTracks.find((track) =>
      track.tags.some((tag) => node.tags.includes(tag)),
    )?.id ?? "rpg"
  );
}

export const historyRoutes = [
  {
    id: "mobile",
    title: "游戏装进口袋，玩法怎样改变？",
    text: "掌机移植、按键手机、手指划动与现实位置各有不同约束。这是跨品类的平台比较；只有有来源的作品关系才连线，不把所有移动游戏写成同一谱系。",
    english: {
      title: "What changes when games fit in a pocket?",
      text: "Compare handheld ports, phone keypads, swipes and location-based play. These platforms impose different constraints. Only documented relationships have connecting lines.",
    },
    ids: ["tetris", "tetris-game-boy", "snake-nokia", "angry-birds", "angry-birds-reloaded", "fruit-ninja", "fruit-ninja-hd-2012", "shared-touch-play", "monument-valley", "ingress", "pokemon-go"],
  },
  {
    id: "practice",
    title: "技巧，怎样变得可学可练？",
    text: "比较格斗的操作门槛、赛车的练习反馈与体感的动作精度。点选查看每条变化的依据；同属练习问题并不表示互相影响。",
    english: {
      title: "How do players learn a skill?",
      text: "Compare fighting game inputs, feedback in racing games and precision in motion controls. Select an example to check the evidence. Similar practice problems alone cannot establish influence.",
    },
    ids: ["street-fighter-ii", "virtua-fighter", "virtua-fighter-2", "virtua-fighter-4", "tekken", "street-fighter-6", "virtua-racing", "daytona-usa", "trackmania", "gran-turismo", "gran-turismo-7", "gt7-spec-iii", "driving-data-feedback", "wii-sports", "wii-sports-resort"],
  },
  {
    id: "mods",
    title: "玩家怎样把游戏改成另一种游戏？",
    text: "从射击模组、英雄地图到工厂自动化，对照宿主工具如何支持不同玩法。DotA的创作与公开版本分开标年；这里有数条分支，不是一条单线进化史。",
    english: {
      title: "How do players turn one game into another?",
      text: "Compare shooter mods, hero maps and factory automation. Follow several branches from the tools each game provides. The dates distinguish the creation and public release of DotA.",
    },
    ids: ["quake", "team-fortress-quake", "team-fortress-2", "half-life", "counter-strike-mod", "warcraft-iii", "warcraft-iii-frozen-throne", "dota-eul", "dota-allstars", "league-of-legends", "dota-2", "minecraft", "buildcraft", "factorio"],
  },
  {
    id: "performance",
    title: "跟上音乐，还是一起成为乐队？",
    text: "比较脚步、音轨切换、吉他演奏与乐队协作。FreQuency到Amplitude、Guitar Hero到Rock Band各有作者依据；DDR的并置不代表直接影响其他作品。",
    english: {
      title: "What turns a rhythm game into a band?",
      text: "Compare footwork, track switching, guitar parts and playing together. Creators discuss links from FreQuency to Amplitude and Guitar Hero to Rock Band. Dance Dance Revolution offers a comparison only.",
    },
    ids: ["dance-dance-revolution", "frequency", "amplitude-2003", "guitar-hero", "rock-band", "ensemble-performance", "super-beat-sports"],
  },
  {
    id: "runs",
    title: "失败之后，什么留下来？",
    text: "从每局重建的地城，经动作与平台结构的转译，到让角色记住死亡的叙事。点选节点查看具体变化；只把有来源支持的关系画成连线。",
    english: {
      title: "What survives a failed run?",
      text: "Follow changing dungeons, action games and platformers through to stories where characters remember death. Select a node to see what changed and which sources support the link.",
    },
    ids: [
      "magic-the-gathering",
      "dominion",
      "rogue",
      "moria",
      "angband",
      "diablo",
      "procedural-run-structure",
      "spelunky",
      "dead-cells",
      "hades",
      "slay-the-spire",
      "vampire-survivors",
      "luck-be-a-landlord",
      "balatro",
      "hades-ii-v1",
      "slay-the-spire-2-ea",
      "cooperative-run-deckbuilding",
    ],
  },
  {
    id: "space",
    title: "空间怎样成为玩法？",
    text: "对照能力解锁的回访、三维战斗的目标锁定与开放世界的系统规则。这是一组比较阅读，不宣称所有作品构成单一影响链。",
    english: {
      title: "How does space shape play?",
      text: "Compare revisiting areas with new abilities, targeting in 3D combat and interacting systems in open worlds. Each connection needs its own evidence.",
    },
    ids: [
      "metroid",
      "super-metroid",
      "castlevania-symphony-of-the-night",
      "ocarina-of-time",
      "super-mario-64",
      "super-mario-3d-land",
      "metroid-prime-jp",
      "narbacular-drop",
      "portal",
      "portal-2",
      "dark-souls",
      "outer-wilds",
      "monument-valley",
      "three-dimensional-goal-guidance",
      "curiosity-in-changing-world",
      "ultima",
      "jx3-yidai-zongshi",
      "genshin-impact",
      "grand-theft-auto",
      "breath-of-the-wild",
      "hollow-knight",
      "dead-cells",
    ],
  },
  {
    id: "worlds",
    title: "从通关到生活在世界里",
    text: "资源竞争、日常模拟、在线社群和自由建造让目标来源变得多样。有来源的影响与相似关系分别标记；未连线的对象仍可比较阅读。",
    english: {
      title: "What makes a world feel lived in?",
      text: "Compare goals that emerge from scarce resources, daily routines, online communities and free building. The map distinguishes documented influence from similarity. You can also compare unconnected examples.",
    },
    ids: [
      "mule",
      "simcity",
      "civilization",
      "mud-1978-prototype",
      "mud-bcpl",
      "dikumud",
      "lineage",
      "legendmud",
      "ultima-online",
      "dwarf-fortress",
      "factorio",
      "dyson-sphere-program",
      "the-sims",
      "everquest",
      "eve-online",
      "world-of-warcraft",
      "minecraft",
    ],
  },
];

export const historyRelationLabels: Record<string, string> = {
  "direct-influence": "直接影响",
  "derived-variant": "派生变体",
  fusion: "结构融合",
  revival: "复兴",
  "parallel-origin": "平行产生",
  "structural-similarity": "机制比较",
  "prototype-to-product": "原型到产品",
  "commercialized-as": "商业化改作",
  "design-response": "设计回应",
  disputed: "存在争议",
};
export const historyStatusLabels: Record<string, string> = {
  confirmed: "直接来源支持",
  credible: "历史综合",
  inferred: "推断",
  disputed: "有争议",
};
export const historyKindLabels: Record<string, string> = {
  game: "作品",
  "tabletop-game": "桌面游戏",
  innovation: "创新观察",
  category: "类别形成",
  "experimental-apparatus": "实验设备",
  "experimental-program": "实验程序",
  "system-prototype": "系统原型",
  "commercial-hardware": "商业硬件",
};

export function historyFor(locale: Locale) {
  return {
    eras: historyEras.map((era) => ({ ...era, title: locale === "en" ? era.english : era.title })),
    tracks: historyTracks.map((track) => locale === "en" ? { ...track, ...track.english } : track),
    routes: historyRoutes.map((route) => locale === "en" ? { ...route, ...route.english } : route),
  };
}

export function historyNeighborhood(
  id: string,
  relations: Catalog["atlasRelations"],
) {
  const edges = relations.filter(
    (edge) => edge.fromId === id || edge.toId === id,
  );
  return {
    edges,
    nodeIds: new Set([
      id,
      ...edges.flatMap((edge) => [edge.fromId, edge.toId]),
    ]),
  };
}
