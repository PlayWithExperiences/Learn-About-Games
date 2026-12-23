#!/usr/bin/env node
/**
 * Convert a PNG artifact to WebP using Learn-About-Games' sharp dependency and verify dimensions.
 *
 * Usage:
 *   node automation/convert-webp.mjs <src.png> <dst.webp> --mode <lossy|lossless> [--quality 82]
 */
import fs from 'node:fs/promises';
import path from 'node:path';
import sharp from 'sharp';

function parseArgs(argv) {
  const positional = [];
  const opts = { mode: 'lossy', quality: 82 };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === '--mode' && i + 1 < argv.length) {
      opts.mode = argv[++i];
    } else if (arg === '--quality' && i + 1 < argv.length) {
      opts.quality = Number(argv[++i]);
    } else if (arg.startsWith('--mode=')) {
      opts.mode = arg.slice('--mode='.length);
    } else if (arg.startsWith('--quality=')) {
      opts.quality = Number(arg.slice('--quality='.length));
    } else if (arg.startsWith('-')) {
      throw new Error(`Unknown flag: ${arg}`);
    } else {
      positional.push(arg);
    }
  }
  if (positional.length !== 2) {
    throw new Error('Usage: convert-webp.mjs <src.png> <dst.webp> --mode <lossy|lossless> [--quality 82]');
  }
  if (!['lossy', 'lossless'].includes(opts.mode)) {
    throw new Error(`Unsupported mode: ${opts.mode}`);
  }
  if (!Number.isInteger(opts.quality) || opts.quality < 1 || opts.quality > 100) {
    throw new Error(`Invalid quality: ${opts.quality}`);
  }
  return { src: positional[0], dst: positional[1], ...opts };
}

async function main() {
  const { src, dst, mode, quality } = parseArgs(process.argv.slice(2));
  const srcBytes = await fs.readFile(src);
  if (srcBytes.length < 16) {
    throw new Error(`Source image too small: ${src}`);
  }
  const srcMeta = await sharp(srcBytes).metadata();
  if (!srcMeta.width || !srcMeta.height) {
    throw new Error(`Source image has invalid dimensions: ${src}`);
  }

  const webpOpts = mode === 'lossless'
    ? { lossless: true, effort: 4 }
    : { quality, effort: 4 };

  const outBytes = await sharp(srcBytes).webp(webpOpts).toBuffer();
  if (outBytes.length < 16 || outBytes.toString('ascii', 0, 4) !== 'RIFF' || outBytes.toString('ascii', 8, 12) !== 'WEBP') {
    throw new Error('Encoded output is not a valid WebP container');
  }
  const dstMeta = await sharp(outBytes).metadata();
  if (dstMeta.format !== 'webp' || dstMeta.width !== srcMeta.width || dstMeta.height !== srcMeta.height) {
    throw new Error(
      `WebP verification failed: expected ${srcMeta.width}x${srcMeta.height} webp, got ${dstMeta.width}x${dstMeta.height} ${dstMeta.format}`,
    );
  }

  await fs.mkdir(path.dirname(dst), { recursive: true });
  const tmp = `${dst}.tmp-${process.pid}`;
  try {
    await fs.writeFile(tmp, outBytes);
    await fs.rename(tmp, dst);
  } catch (err) {
    await fs.rm(tmp, { force: true }).catch(() => {});
    throw err;
  }

  process.stdout.write(
    `${JSON.stringify({
      src_bytes: srcBytes.length,
      dst_bytes: outBytes.length,
      width: dstMeta.width,
      height: dstMeta.height,
      mode,
      quality: mode === 'lossy' ? quality : null,
      format: 'webp',
    })}\n`,
  );
}

main().catch((err) => {
  process.stderr.write(`${err?.message || err}\n`);
  process.exit(1);
});
