#!/usr/bin/env node
/* Each page shows its specimens as live text, and as drawings where the browser does not apply the
   font's rules (#81).

   Expected, on the home, Alphabet and Short forms pages:
   - as built: the probe in site.js finds the rules applied, so every specimen's text is shown and
     every drawing beside it is hidden, apart from the drawn-only ones (the bar's mark);
   - with the rules not applied (a stylesheet added before the page loads turns the contractions
     off on the live text, as a browser that drops them would): the page is marked moon-drawn,
     every drawing is shown and every text is hidden;
   - with scripts off: the text is shown and the drawings are hidden.

   Usage: node tests/specimens.js [build/site] [--shots DIR]
   Needs a built site (make site) and Playwright with Chromium. WebKit runs when Playwright has it;
   when it does not, the run says so rather than passing in its name. */
'use strict';
const path = require('path');
const fs = require('fs');
const { chromium, webkit } = require('playwright');

const args = process.argv.slice(2);
const shotsAt = args.indexOf('--shots');
const shots = shotsAt >= 0 ? args.splice(shotsAt, 2)[1] : null;
const site = path.resolve(args[0] || 'build/site');
const PAGES = ['index.html', 'alphabet/index.html', 'short-forms/index.html'];
const NOT_APPLIED = '.mn__text { font-feature-settings: "calt" 0, "clig" 0, "liga" 0 !important; }';

/* What the reader sees of each specimen: counts of shown texts and shown drawings, and how many
   specimens there are. Drawn-only specimens are counted apart. */
function seen() {
  const shown = (el) => el && getComputedStyle(el).display !== 'none' &&
    getComputedStyle(el).visibility !== 'hidden';
  const boxes = [...document.querySelectorAll('.mn:not(.mn--drawn)')];
  return {
    drawn: document.documentElement.classList.contains('moon-drawn'),
    waiting: document.documentElement.classList.contains('moon-wait'),
    specimens: boxes.length,
    texts: boxes.filter((b) => shown(b.querySelector('.mn__text'))).length,
    drawings: boxes.filter((b) => shown(b.querySelector('svg'))).length,
  };
}

async function settled(page, scripts) {
  if (scripts) {
    await page.waitForFunction(() => !document.documentElement.classList.contains('moon-wait'),
                               null, { timeout: 10000 });
  }
  return page.evaluate(seen);
}

function expect(faults, where, state, want) {
  if (!state.specimens) { faults.push(`${where}: no specimen found`); return; }
  const texts = want === 'text' ? state.specimens : 0;
  const drawings = want === 'text' ? 0 : state.specimens;
  if (state.waiting || state.drawn !== (want === 'drawing') ||
      state.texts !== texts || state.drawings !== drawings) {
    faults.push(`${where}: wanted every specimen as ${want}, got ${JSON.stringify(state)}`);
  }
}

(async () => {
  const { testBrowser } = await import('./test-browser.mjs');
  if (!fs.existsSync(path.join(site, 'index.html'))) {
    console.error(`no built site at ${site}: run make site first`);
    process.exit(2);
  }
  const faults = [];
  let engines = 0;
  for (const engine of [chromium, webkit]) {
    let browser;
    try { browser = await engine.launch(engine === chromium ? testBrowser(engine.executablePath()) : {}); } catch (error) {
      console.log(`${engine.name()}: not run, Playwright has no ${engine.name()} here`);
      continue;
    }
    engines++;
    const runs = [
      ['as built', { javaScriptEnabled: true }, null, 'text'],
      ['rules not applied', { javaScriptEnabled: true }, NOT_APPLIED, 'drawing'],
      ['scripts off', { javaScriptEnabled: false }, null, 'text'],
    ];
    for (const [name, options, css, want] of runs) {
      const context = await browser.newContext({ ...options, viewport: { width: 1280, height: 900 } });
      if (css) {
        // In the head as soon as there is one, so it is in force before site.js runs.
        await context.addInitScript((rule) => {
          const add = () => {
            if (!document.head) { return false; }
            const style = document.createElement('style');
            style.textContent = rule;
            document.head.appendChild(style);
            return true;
          };
          if (!add()) {
            new MutationObserver((_, watch) => { if (add()) { watch.disconnect(); } })
              .observe(document, { childList: true, subtree: true });
          }
        }, css);
      }
      for (const file of PAGES) {
        const page = await context.newPage();
        await page.goto('file://' + path.join(site, file));
        const state = await settled(page, options.javaScriptEnabled);
        expect(faults, `${engine.name()}, ${name}, ${file}`, state, want);
        if (shots) {
          fs.mkdirSync(shots, { recursive: true });
          const shot = `${engine.name()}-${name.replace(/ /g, '-')}-${file.replace(/\W+/g, '-')}.png`;
          await page.screenshot({ path: path.join(shots, shot) });
        }
        await page.close();
      }
      await context.close();
    }
    await browser.close();
    console.log(`${engine.name()}: checked ${PAGES.length} pages three ways`);
  }
  if (!engines) { console.error('no engine ran'); process.exit(2); }
  faults.forEach((f) => console.log('FAIL ' + f));
  console.log(faults.length ? `${faults.length} page state(s) wrong` : 'every page shows text, or drawings where the rules are not applied');
  process.exit(faults.length ? 1 : 0);
})();
