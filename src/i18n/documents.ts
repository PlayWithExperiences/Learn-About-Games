export const projectDocuments: Record<string, { title: string; summary: string; link: string; action: string }> = {
  readme: {
    title: 'Project README',
    summary: 'Learn About Games connects design knowledge, capabilities, learning resources and game history. Explore a question on the map, look at a career profile or follow a source in the Innovation Atlas.',
    link: 'map/',
    action: 'Explore the capability map',
  },
  roadmap: {
    title: 'Roadmap',
    summary: 'The roadmap tracks priorities for the map, the resource library and the history of game design. Plans can change as new evidence and contributions arrive.',
    link: 'devlog/',
    action: 'Read the development log',
  },
  changelog: {
    title: 'Changelog',
    summary: 'The changelog records changes to the site and catalog. The development log explains why the project took each direction.',
    link: 'devlog/',
    action: 'Browse development decisions',
  },
  methodology: {
    title: 'Methodology',
    summary: 'The map separates framework concepts, practical capabilities and background topics. The library distinguishes publishers from individual works and their access versions. The atlas distinguishes evidence of influence from comparison.',
    link: 'egds/',
    action: 'Read about EGDS',
  },
  contributing: {
    title: 'Contributing',
    summary: 'Suggest changes in a GitHub issue or pull request. Include the original URL, title, creator, language, access terms and relevant topics. For a historical relationship, give its direction, supporting sources and any counterevidence.',
    link: 'project/methodology/',
    action: 'Review the methodology',
  },
};

// These are index labels. Each entry points to its original Chinese article.
const devlogTitles: Record<string, string> = {
  '2026-08-08-m0-vertical-slice': 'Why the first prototype covered one complete journey',
  '2026-08-08-project-origin': 'The origins of Learn About Games',
  '2026-08-09-v02-knowledge-network': 'Why v0.2 uses a knowledge network',
  '2026-08-11-integrated-exploration-refinement': 'Bringing the exploration tools together',
  '2026-08-12-egds-method-page': 'Why EGDS has its own introduction',
  '2026-08-12-horizontal-egds-genre-atlas': 'Map orientation and genre lineages',
  '2026-08-12-reversible-maps-and-resource-depth': 'Reversible map interactions and primary learning sources',
  '2026-08-13-evidence-depth-and-selective-lineages': 'Evidence and selected genre histories',
  '2026-08-15-density-and-game-developer-batch': 'Page density and the Game Developer collection',
  '2026-08-15-innovation-event-atlas': 'Making innovation events the focus of the atlas',
  '2026-08-15-resource-300-expansion': 'Expanding the library beyond 300 resources',
  '2026-08-15-resource-density-and-batch-j': 'Library layout and collection batch J',
  '2026-08-15-resource-search-and-500-gdc': 'Search and the first 1,100 resources',
  '2026-08-16-event-first-atlas-route': 'Events and their examples in the Innovation Atlas',
  '2026-08-16-game-feel-learning-path': 'A pilot learning path for game feel and feedback',
  '2026-08-16-game-feel-path-facets': 'Overlapping areas of focus in the learning path',
  '2026-08-16-global-audit': 'Reviewing the library, map and site behavior',
  '2026-08-16-learning-path-facet-audit': 'Checking the evidence for learning path filters',
  '2026-08-16-resource-1000-and-rts-events': 'New resources and real-time strategy innovations',
  '2026-08-20-youtube-channel-expansion': 'Adding official game development channels',
  '2026-08-22-content-target-audit': 'Reviewing coverage in the library and atlas',
  '2026-09-10-egds-v03-sharing': 'Adopting EGDS v0.3 and reopening public access',
  '2026-09-12-evidence-expansion': 'Documenting the connections between games',
  '2026-09-12-how-gameplay-changes': 'Mods, 3D space and portable games',
  '2026-09-12-innovation-history-overview': 'From the historical overview to the evidence',
  '2026-09-13-atlas-full-verification': 'Reviewing claims and sources in the Innovation Atlas',
  '2026-10-14-research-directory-in-gpa': 'Moving the research directory to Game Program Atlas',
  '2026-11-10-pwe-ui-baseline': 'Adopting the shared PlayWithExperiences interface',
  '2026-12-14-study-materials': 'Chinese study companions for original videos',
};

export const devlogTitle = (id: string) =>
  devlogTitles[id.replace(/\.md$/, '')] ?? 'Development log · ' + id.slice(0, 10);
