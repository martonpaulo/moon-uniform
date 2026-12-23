#!/usr/bin/env node
/* The rules of the home page's demonstration that can be wrong (#132), run in Node with no browser.

   Expected:
   - letters(): a typed value gives its English letters, lower case, at most 12; anything else is
     left out; a value with no letter gives the fallback word, so the row is never empty;
   - reading(): a reading starts on the first sign, crosses each sign in turn, ends on the last,
     and is over (null) at the end of its time;
   - signSize(): a wide row shares its width among the signs, a narrow one sets five to a line, and
     a sign is never under 44 px or over 230 px;
   - under(): a point names exactly the signs whose boxes hold it, edges included.

   Usage: node tests/home_demo.js */
'use strict';
const assert = require('assert');
const path = require('path');
const demo = require(path.join(__dirname, '..', 'site', 'static', 'home.js'));

assert.deepStrictEqual(demo.letters('touch'), ['t', 'o', 'u', 'c', 'h']);
assert.deepStrictEqual(demo.letters('Moon Type!'), ['m', 'o', 'o', 'n', 't', 'y', 'p', 'e']);
assert.deepStrictEqual(demo.letters('café 2'), ['c', 'a', 'f']);
assert.deepStrictEqual(demo.letters(''), ['m', 'o', 'o', 'n']);
assert.deepStrictEqual(demo.letters('123 ?'), ['m', 'o', 'o', 'n']);
assert.strictEqual(demo.letters('abcdefghijklmnopqrstuvwxyz').length, demo.MAX);
assert.strictEqual(demo.MAX, 12);

assert.deepStrictEqual(demo.reading(0, 5), { index: 0, across: 0 });
assert.deepStrictEqual(demo.reading(-0.2, 5), { index: 0, across: 0 }, 'before the start it waits on the first sign');
assert.deepStrictEqual(demo.reading(0.5, 4), { index: 2, across: 0 });
const middle = demo.reading(0.3, 5);
assert.strictEqual(middle.index, 1);
assert.ok(Math.abs(middle.across - 0.5) < 1e-9);
assert.strictEqual(demo.reading(0.999, 5).index, 4, 'the last moment is on the last sign');
assert.strictEqual(demo.reading(1, 5), null);
assert.strictEqual(demo.reading(0.5, 0), null, 'nothing to read');

assert.strictEqual(demo.signSize(1000, 5, false), 196);
assert.strictEqual(demo.signSize(1000, 10, false), 98);
assert.strictEqual(demo.signSize(1000, 3, false), 196, 'a short word is set as five, not huge');
assert.strictEqual(demo.signSize(5000, 5, false), 230);
assert.strictEqual(demo.signSize(200, 12, false), 44);
assert.strictEqual(demo.signSize(350, 12, true), 68.6, 'a narrow row sets five to a line');

const boxes = [
  { left: 0, right: 100, top: 0, bottom: 200 },
  { left: 100, right: 200, top: 0, bottom: 200 },
  { left: 0, right: 100, top: 200, bottom: 400 },
];
assert.deepStrictEqual(demo.under(50, 50, boxes), [0]);
assert.deepStrictEqual(demo.under(100, 50, boxes), [0, 1], 'an edge touches both signs');
assert.deepStrictEqual(demo.under(150, 300, boxes), []);
assert.deepStrictEqual(demo.under(50, 300, boxes), [2]);

console.log('home_demo: letters, reading, sign size and hit test as expected');
