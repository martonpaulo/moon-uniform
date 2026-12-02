#!/usr/bin/env node
/* The Try it page lets a reader try every variant the font has (#95).

   Expected, in a real browser on the built page:
   - one Alternates checkbox per stylistic set, ss01 to ss07;
   - each set, turned on, reaches the live text: its tag is in the output's font-feature-settings,
     together with the chosen level's own features (an inline value replaces the class's);
   - turned off again, the inline value is gone and the level's class sets the text alone;
   - Dotty in the weight menu sets the text in Moon Uniform Dotty, and Regular sets it back;
   - the sentence repeated from Short forms is gone.

   Usage: node tests/try_page.js [build/site]
   Needs a built site (make site) and Playwright with Chromium. */
'use strict';
const path = require('path');
const { chromium } = require('playwright');

const site = path.resolve(process.argv[2] || 'build/site');
const SETS = ['ss01', 'ss02', 'ss03', 'ss04', 'ss05', 'ss06', 'ss07'];

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(site, 'try', 'index.html'));
  const problems = [];
  const style = () => page.evaluate(() => {
    const out = document.getElementById('output');
    return { features: out.style.fontFeatureSettings, family: getComputedStyle(out).fontFamily,
             className: out.className };
  });

  const boxes = await page.$$eval('input[name="alternate"]', (all) => all.map((b) => b.value));
  if (boxes.join() !== SETS.join()) {
    console.log(`alternates: ${JSON.stringify(boxes.join())} instead of ${SETS.join()}`);
    await browser.close();
    process.exit(1);
  }

  await page.check('input[name="level"][value="g1"]');
  for (const tag of SETS) {
    await page.check(`input[name="alternate"][value="${tag}"]`);
    const on = await style();
    // the browser writes "ss01" 1 back as "ss01"
    if (!new RegExp(`"${tag}"( 1)?(,|$)`).test(on.features) || !on.features.includes('"clig" 0')) {
      problems.push(`${tag} with Grade 1: font-feature-settings is ${JSON.stringify(on.features)}`);
    }
    await page.uncheck(`input[name="alternate"][value="${tag}"]`);
    const off = await style();
    if (off.features !== '' || !/\bg1\b/.test(off.className)) {
      problems.push(`${tag} off: font-feature-settings ${JSON.stringify(off.features)}, class ${off.className}`);
    }
  }

  await page.selectOption('#weight', 'dotty');
  if (!(await style()).family.includes('Moon Uniform Dotty')) { problems.push('Dotty: the text is not set in Moon Uniform Dotty'); }
  await page.selectOption('#weight', '400');
  if ((await style()).family.includes('Dotty')) { problems.push('Regular after Dotty: still Dotty'); }

  const text = await page.textContent('main');
  if (/each\s+cell\s+saved/i.test(text)) { problems.push('the sentence repeated from Short forms is still there'); }

  await browser.close();
  problems.forEach((line) => console.log(line));
  if (problems.length) { console.log(`${problems.length} problem(s)`); process.exit(1); }
  console.log(`try page: ${SETS.length} alternates with every level, Dotty, pass`);
})();
