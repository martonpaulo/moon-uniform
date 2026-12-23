/* The home page's demonstration (#132): a row of raised Moon letters. A finger or the pointer
   that passes over a sign reads it, and the page names it; typing changes the word; the button
   reads the signs one after another, for a visitor who uses only the keyboard.

   The first state, the word read and named, is written into the page, so it reads with scripts
   off. The rules that can be wrong are the four functions at the top, which tests/home_demo.js
   runs in Node with no browser. */
(function () {
  'use strict';

  var MAX = 12;           // the field's maxlength: twelve signs still fit a phone in three rows
  var FALLBACK = 'moon';  // what the row shows while the field holds no letter
  var START = 500;        // ms before the reading starts, so the eye finds the row first
  var LENGTH = 2600;      // ms the reading takes, whatever the length of the word
  var STEP = 400;         // ms per sign when the visitor asks for reduced motion
  var PER_LINE = 5;       // signs on one line of a narrow row, and the fewest a wide row is set for
  var SMALLEST = 44;      // px: a sign is never smaller than a fingertip's target
  var LARGEST = 230;      // px: the drawing's largest sign
  var FILL = 0.98;        // the share of its cell a sign takes, so neighbours never touch
  var TIP_HEIGHT = 0.42;  // where the fingertip crosses a sign, as a share of its height from the top
  var IN_VIEW = 0.5;      // the share of the row on screen before it reads itself

  /* The signs a typed value sets: its English letters, lower case, at most MAX. The demonstration
     names letters only, so anything else is left out rather than drawn as a sign it is not. */
  function letters(value) {
    var only = String(value).replace(/[^a-z]/gi, '').slice(0, MAX).toLowerCase();
    return (only || FALLBACK).split('');
  }

  /* Where a reading is after a share of its time: which sign, and how far across it, or null when
     it has passed the last one. */
  function reading(progress, count) {
    if (progress >= 1 || count < 1) { return null; }
    var at = Math.max(0, progress) * count;
    var index = Math.min(count - 1, Math.floor(at));
    return { index: index, across: at - index };
  }

  /* The size of one sign, in px: the row's width shared by the signs, never smaller than a finger
     or larger than the drawing's 230 px. A narrow row sets five to a line and wraps the rest. */
  function signSize(width, count, narrow) {
    var perLine = narrow ? PER_LINE : Math.max(PER_LINE, count);
    return Math.max(SMALLEST, Math.min(LARGEST, width / perLine * FILL));
  }

  /* The signs under a point: the index of each box that holds it. */
  function under(x, y, boxes) {
    var found = [];
    boxes.forEach(function (box, index) {
      if (x >= box.left && x <= box.right && y >= box.top && y <= box.bottom) { found.push(index); }
    });
    return found;
  }

  if (typeof module === 'object' && module.exports) {
    module.exports = { letters: letters, reading: reading, signSize: signSize, under: under, MAX: MAX };
    return;
  }

  var row = document.getElementById('demo-row');
  var field = document.getElementById('demo-word');
  var button = document.getElementById('demo-read');
  var weights = document.getElementById('demo-weight');
  var status = document.getElementById('demo-status');
  if (!row || !field || !button || !weights) { return; }
  var tip = row.querySelector('.fingertip');
  var still = window.matchMedia('(prefers-reduced-motion: reduce)');
  var narrow = window.matchMedia('(max-width: 63.99rem)');
  var signs = [].slice.call(row.querySelectorAll('span'));
  var run = 0;   // each new reading or pointer pass ends the one before it

  function weight() {
    var checked = weights.querySelector('input:checked');
    return checked ? checked.value : '700';
  }

  function fit() {
    row.style.setProperty('--sign', signSize(row.clientWidth, signs.length, narrow.matches) + 'px');
  }

  function sign(letter) {
    var box = document.createElement('span');
    var shape = document.createElement('b');
    var name = document.createElement('em');
    shape.textContent = letter.toUpperCase();
    shape.lang = 'und';
    shape.setAttribute('aria-hidden', 'true');
    name.textContent = letter;
    box.append(shape, name);
    box.className = 'on';
    return box;
  }

  function draw() {
    signs.forEach(function (box) { box.remove(); });
    signs = letters(field.value).map(sign);
    signs.forEach(function (box) { row.append(box); });
    row.style.setProperty('--weight', weight());
    fit();
  }

  function all(on) {
    signs.forEach(function (box) { box.classList.toggle('on', on); });
  }

  function touch(x, y) {
    var frame = row.getBoundingClientRect();
    tip.style.left = (x - frame.left) + 'px';
    tip.style.top = (y - frame.top) + 'px';
    tip.classList.add('is-on');
    under(x, y, signs.map(function (box) { return box.getBoundingClientRect(); }))
      .forEach(function (index) { signs[index].classList.add('on'); });
  }

  function done(announce) {
    all(true);
    tip.classList.remove('is-on');
    if (announce && status) { status.textContent = 'Read: ' + signs.map(function (box) { return box.lastChild.textContent; }).join(', ') + '.'; }
  }

  /* Reads the row once, and with announce says the letters to a screen reader. A moving fingertip crosses each sign; with reduced motion nothing moves,
     and the signs are read one after another in place. */
  function read(announce) {
    var id = ++run;
    all(false);
    if (status) { status.textContent = ''; }
    if (still.matches) {
      var next = 0;
      var stepOn = function () {
        if (id !== run) { return; }
        if (next >= signs.length) { done(announce); return; }
        signs[next].classList.add('on');
        next += 1;
        window.setTimeout(stepOn, STEP);
      };
      window.setTimeout(stepOn, STEP);
      return;
    }
    var begun = null;
    var frame = function (now) {
      if (id !== run) { return; }
      if (begun === null) { begun = now; }
      var at = reading((now - begun - START) / LENGTH, signs.length);
      if (!at) { done(announce); return; }
      var box = signs[at.index].getBoundingClientRect();
      touch(box.left + box.width * at.across, box.top + box.height * TIP_HEIGHT);
      window.requestAnimationFrame(frame);
    };
    window.requestAnimationFrame(frame);
  }

  row.addEventListener('pointerenter', function () { run += 1; all(false); });
  row.addEventListener('pointermove', function (event) { run += 1; touch(event.clientX, event.clientY); });
  row.addEventListener('pointerleave', function () { tip.classList.remove('is-on'); all(true); });
  row.addEventListener('pointercancel', function () { tip.classList.remove('is-on'); all(true); });
  field.addEventListener('input', function () { run += 1; tip.classList.remove('is-on'); draw(); });
  weights.addEventListener('change', function () { row.style.setProperty('--weight', weight()); });
  button.addEventListener('click', function () { read(true); });
  window.addEventListener('resize', fit);

  draw();
  row.classList.add('is-live');

  /* The row reads itself once, the first time most of it is on the screen; never with reduced
     motion, where nothing moves alone. */
  if (!still.matches && 'IntersectionObserver' in window) {
    var watch = new IntersectionObserver(function (entries) {
      if (entries.some(function (entry) { return entry.isIntersecting; })) {
        watch.disconnect();
        read(false);
      }
    }, { threshold: IN_VIEW });
    watch.observe(row);
  }
})();
