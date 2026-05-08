// Render an HTML file to a 5s, 1080×1080, 30fps MP4 via Puppeteer.
//
// Usage:
//   node lib/html_to_mp4.js <input.html> <output.mp4>
//
// Notes:
//   * Uses Puppeteer's page.screencast() API (native MP4 recording, requires FFmpeg).
//   * Falls back to @ffmpeg-installer/ffmpeg if a system ffmpeg is not on PATH.
//   * Output is square (1080×1080) — LinkedIn's preferred animated post format.

import { existsSync } from 'node:fs';
import { createRequire } from 'node:module';
import { resolve, isAbsolute } from 'node:path';
import { pathToFileURL } from 'node:url';
import puppeteer from 'puppeteer';

const require = createRequire(import.meta.url);

const VIEWPORT = { width: 1080, height: 1080, deviceScaleFactor: 1 };
const RECORD_DURATION_MS = 5000;
const PRE_RECORD_DELAY_MS = 300;
const FPS = 30;

function resolveFfmpegPath() {
  try {
    return require('@ffmpeg-installer/ffmpeg').path;
  } catch {
    return 'ffmpeg'; // falls back to system PATH
  }
}

async function htmlToMp4(inputPath, outputPath) {
  const absInput = isAbsolute(inputPath) ? inputPath : resolve(process.cwd(), inputPath);
  const absOutput = isAbsolute(outputPath) ? outputPath : resolve(process.cwd(), outputPath);

  if (!existsSync(absInput)) {
    throw new Error(`Input HTML not found: ${absInput}`);
  }

  const browser = await puppeteer.launch({
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox'],
  });

  try {
    const page = await browser.newPage();
    await page.setViewport(VIEWPORT);
    await page.goto(pathToFileURL(absInput).href, { waitUntil: 'networkidle0' });

    // Give CSS / JS animations a moment to settle into their first frame.
    await new Promise((r) => setTimeout(r, PRE_RECORD_DELAY_MS));

    const recorder = await page.screencast({
      path: absOutput,
      fps: FPS,
      ffmpegPath: resolveFfmpegPath(),
    });

    await new Promise((r) => setTimeout(r, RECORD_DURATION_MS));
    await recorder.stop();

    return absOutput;
  } finally {
    await browser.close();
  }
}

async function main() {
  const [, , input, output] = process.argv;
  if (!input || !output) {
    console.error('Usage: node lib/html_to_mp4.js <input.html> <output.mp4>');
    process.exit(1);
  }

  try {
    const path = await htmlToMp4(input, output);
    console.log(`✓ Wrote ${path}`);
  } catch (err) {
    console.error(`✗ ${err.message}`);
    process.exit(1);
  }
}

// Run when invoked directly.
if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  await main();
}

export { htmlToMp4 };
