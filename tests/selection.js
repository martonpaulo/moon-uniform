#!/usr/bin/env node
/* A selection in the live tester never ends inside a Moon sign (#50).

   Every Moon glyph is a whole number of 1000-unit cells, and the font's ligature carets sit on the
   cell boundaries, so a highlight edge is right exactly when it falls on the cell grid of its line.
   Expected: for every level of shortening, at desktop width and at 375 px, every selection made by
   dragging the pointer from the first letter to the middle of each letter has both edges of every
   highlighted line on the grid.

   Usage: node tests/selection.js [build/site] [--shots DIR]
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
const page_url = 'file://' + path.join(site, 'try', 'index.html');
const TOLERANCE = 0.02;   // of one cell: sub-pixel rounding
const WIDTHS = [1280, 375];

async function check(page, level, width) {
  await page.evaluate((value) => {
    const radio = document.querySelector('input[name="level"][value="' + value + '"]');
    radio.checked = true;
    radio.dispatchEvent(new Event('change'));
  }, level);
  const letters = await page.evaluate(() => {
    const node = document.getElementById('output').firstChild;
    const out = [];
    for (let i = 0; i < node.length; i++) {
      const r = document.createRange();
      r.setStart(node, i); r.setEnd(node, i + 1);
      const b = r.getBoundingClientRect();
      if (b.width > 0) { out.push({ i, x: b.left + b.width / 2, y: b.top + b.height / 2 }); }
    }
    return out;
  });
  const first = letters[0];
  const faults = [];
  const cell = await cellWidth(page);
  let made = 0;
  for (const target of letters) {
    // A press inside the last selection would drag that text instead of starting a new selection.
    await page.evaluate(() => document.getSelection().removeAllRanges());
    await page.mouse.move(first.x - 0.6 * cell, first.y);
    await page.mouse.down();
    await page.mouse.move(target.x, target.y, { steps: 2 });
    await page.mouse.up();
    const off = await page.evaluate((tolerance) => {
      const output = document.getElementById('output');
      const cell = parseFloat(getComputedStyle(output).fontSize);
      const style = getComputedStyle(output);
      const left = output.getBoundingClientRect().left + output.clientLeft + parseFloat(style.paddingLeft);
      const selection = document.getSelection();
      // A drag that ends before the middle of the first sign selects nothing, which is right.
      if (!selection.rangeCount || selection.isCollapsed) { return { empty: true }; }
      const box = output.getBoundingClientRect();
      const bad = [];
      for (const r of selection.getRangeAt(0).getClientRects()) {
        // Only the tester's own lines: a drag past its end also highlights the controls below.
        if (r.width === 0 || r.top < box.top - 1 || r.bottom > box.bottom + 1) { continue; }
        for (const x of [r.left, r.right]) {
          const cells = (x - left) / cell;
          if (Math.abs(cells - Math.round(cells)) > tolerance) { bad.push(cells.toFixed(2)); }
        }
      }
      return bad.length ? { text: selection.toString(), edges: bad } : null;
    }, TOLERANCE);
    if (off && off.empty) { continue; }
    made++;
    if (off) { faults.push(`level "${level || 'grade 2'}" at ${width}px, drag to letter ${target.i}: ` +
                          `"${off.text}" ends at cell ${off.edges.join(', ')}`); }
  }
  // Guard against a check that passes because nothing was ever selected.
  if (made < letters.length - 2) { faults.push(`level "${level}" at ${width}px: only ${made} of ${letters.length} drags selected text`); }
  return faults;
}

async function cellWidth(page) {
  return page.evaluate(() => parseFloat(getComputedStyle(document.getElementById('output')).fontSize));
}

(async () => {
  const { testBrowser } = await import('./test-browser.mjs');
  if (!fs.existsSync(path.join(site, 'try', 'index.html'))) {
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
    for (const width of WIDTHS) {
      const page = await browser.newPage({ viewport: { width, height: 900 } });
      await page.goto(page_url);
      await page.evaluate(() => document.fonts.ready);
      const levels = await page.$$eval('input[name="level"]', (radios) => radios.map((r) => r.value));
      for (const level of levels) {
        faults.push(...(await check(page, level, width)).map((f) => `${engine.name()}: ${f}`));
      }
      if (shots) {
        fs.mkdirSync(shots, { recursive: true });
        await page.locator('.stage').screenshot({ path: path.join(shots, `${engine.name()}-${width}.png`) });
      }
      await page.close();
    }
    await browser.close();
    console.log(`${engine.name()}: checked ${WIDTHS.join(' and ')} px`);
  }
  if (!engines) { console.error('no engine ran'); process.exit(2); }
  faults.forEach((f) => console.log('FAIL ' + f));
  console.log(faults.length ? `${faults.length} selection(s) end inside a sign` : 'every selection ends on a sign boundary');
  process.exit(faults.length ? 1 : 0);
})();
