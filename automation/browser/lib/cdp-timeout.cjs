// Shared default timeout for a single CDP command in the NotebookLM browser adapters.
//
// 2026-12-24: the production notebook had grown to 1,417 Studio cards. After an image
// export and a Studio reload, one Runtime.evaluate took >60 s while the page rendered the
// list. A hard-coded 45/60/90 s cap aborted in the middle of that read, and the next
// adapter call found the page still busy. That cascaded into repeated mindmap-export
// timeouts and pre-claim Studio blocks. Waiting longer is safe because every caller still
// has its own bounded process timeout and the page state is server-side.
//
// On 2026-12-24 the measured post-export/reload evaluate took 150-165 s in total on the
// 1,417-card notebook, so 180 s left too little headroom. Default 240 s; override with
// LAG_CDP_COMMAND_TIMEOUT_MS (1000..600000 ms).
const raw = Number(process.env.LAG_CDP_COMMAND_TIMEOUT_MS);
const DEFAULT_CDP_COMMAND_TIMEOUT_MS = Number.isFinite(raw) && raw >= 1000
  ? Math.min(raw, 600000)
  : 240000;

module.exports = { DEFAULT_CDP_COMMAND_TIMEOUT_MS };
