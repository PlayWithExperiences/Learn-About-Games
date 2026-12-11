// Exit only after everything this process printed has reached its reader.
//
// Why: process.exit() stops the process immediately, and writes to a pipe are
// asynchronous. Anything still buffered in the stream is dropped. On 2026-12-11 the Studio
// card list JSON reached 65,760 bytes and every piped read received exactly 65,536 bytes of
// truncated UTF-8 while the probe still exited 0; the collector could not read the panel and
// reported a generation failure instead. Redirecting the same command to a file, whose
// writes are synchronous, produced the complete bytes, which is what identified the cause.
//
// Rule for this directory: never call process.exit() directly. Use exitNow().
const HARD_LIMIT_MS = 5000;
const POLL_MS = 10;

function pending() {
  return (process.stdout.writableLength || 0) + (process.stderr.writableLength || 0);
}

function exitNow(code = 0) {
  const deadline = Date.now() + HARD_LIMIT_MS;
  const step = () => {
    // writableLength counts bytes the stream has not yet handed to the file descriptor.
    // Reaching zero means every byte is with the reader, so terminating now loses nothing.
    if (pending() === 0 || Date.now() >= deadline) {
      process.exit(code);
      return;
    }
    setTimeout(step, POLL_MS);
  };
  step();
}

module.exports = { exitNow };
