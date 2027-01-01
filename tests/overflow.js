#!/usr/bin/env node
/* No site page scrolls sideways on a phone (#113).

   Expected, on every page of the built site at 320, 375 and 390 px wide: the document is no wider
   than the viewport, and no table ends past the edge of the block that holds it. The Alphabet
   page's keyboard map once ended 6 px past a 375 px screen.

   Usage: node tests/overflow.js [build/site]
   Needs a built site (make site) and Playwright with Chromium. WebKit runs when Playwright has it;
   when it does not, the run says so rather than passing in its name. */
'use strict';
const path = require('path');
const fs = require('fs');
const { chromium, webkit } = require('playwright');

const site = path.resolve(process.argv[2] || 'build/site');
const WIDTHS = [320, 375, 390];

/* Every page of the site: each folder's index.html, the home and the 404 page. */
function pages() {
  const found = ['index.html', '404.html'];
  for (const entry of fs.readdirSync(site, { withFileTypes: true })) {
    if (entry.isDirectory() && fs.existsSync(path.join(site, entry.name, 'index.html'))) {
      found.push(entry.name + '/index.html');
    }
  }
  return found.sort();
}

/* How far the page and each table run past their edges, in whole pixels. */
function measure() {
  const root = document.documentElement;
  const tables = [...document.querySelectorAll('table')].map((table, index) => {
    const past = table.getBoundingClientRect().right - table.parentElement.getBoundingClientRect().right;
    return { index, className: table.className, past: Math.round(past) };
  }).filter((table) => table.past > 0);
  return { page: root.scrollWidth - root.clientWidth, tables };
}

(async () => {
  const { testBrowser } = await import('./test-browser.mjs');
  if (!fs.existsSync(path.join(site, 'index.html'))) {
    console.error(`no built site at ${site}: run make site first`);
    process.exit(2);
  }
  const list = pages();
  const faults = [];
  let engines = 0;
  for (const engine of [chromium, webkit]) {
    let browser;
    try { browser = await engine.launch(engine === chromium ? testBrowser(engine.executablePath()) : {}); } catch (error) {
      console.log(`${engine.name()}: not run, Playwright has no ${engine.name()} here`);
      continue;
    }
    engines += 1;
    for (const width of WIDTHS) {
      const page = await browser.newPage({ viewport: { width, height: 800 } });
      for (const name of list) {
        await page.goto('file://' + path.join(site, name));
        await page.evaluate(() => document.fonts.ready);
        const found = await page.evaluate(measure);
        const where = `${engine.name()} ${width}px ${name}`;
        if (found.page > 0) faults.push(`${where}: the page scrolls ${found.page} px sideways`);
        for (const table of found.tables) {
          faults.push(`${where}: table ${table.index} (${table.className}) ends ${table.past} px past its block`);
        }
      }
      await page.close();
    }
    await browser.close();
    console.log(`${engine.name()}: checked ${list.length} pages at ${WIDTHS.join(', ')} px`);
  }
  report(engines, faults);
})();

/* Exit 2 when no browser ran, 1 on any overflow, else 0. */
function report(engines, faults) {
  if (!engines) {
    console.error('no engine ran');
    process.exit(2);
  }
  for (const fault of faults) console.log('FAIL ' + fault);
  console.log(faults.length ? `${faults.length} overflow(s)` : 'no page scrolls sideways on a phone');
  process.exit(faults.length ? 1 : 0);
}
