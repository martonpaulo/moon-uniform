/* Behaviour shared by every page: anything that copies something says so for a moment, then goes
   quiet. One implementation, one confirmation, wired to whatever markup the page contains. */
(function () {
  'use strict';

  function confirmOn(element, milliseconds) {
    element.setAttribute('data-copied', '');
    window.setTimeout(function () { element.removeAttribute('data-copied'); }, milliseconds || 1200);
  }

  function copy(text, element) {
    if (!navigator.clipboard) { return; }
    navigator.clipboard.writeText(text).then(function () { confirmOn(element); });
  }

  /* The bar is sticky, so an anchor has to stop below it. Its height changes when it wraps or when
     the reader enlarges their text, so it is measured rather than assumed. */
  var bar = document.querySelector('.bar');
  if (bar) {
    var publishBarHeight = function () {
      document.documentElement.style.setProperty(
        '--bar-height', bar.getBoundingClientRect().height + 'px');
    };
    publishBarHeight();
    window.addEventListener('resize', publishBarHeight);
    if (window.ResizeObserver) { new ResizeObserver(publishBarHeight).observe(bar); }
  }

  document.querySelectorAll('.code').forEach(function (block) {
    var source = block.querySelector('code');
    if (!source || !navigator.clipboard) { return; }
    var button = document.createElement('button');
    button.type = 'button';
    button.className = 'copy';
    button.textContent = 'Copy';
    button.setAttribute('aria-label', 'Copy this code');
    button.addEventListener('click', function () {
      copy(source.textContent, button);
      button.textContent = 'Copied';
      window.setTimeout(function () { button.textContent = 'Copy'; }, 1200);
    });
    block.appendChild(button);
  });

  /* The explanation behind a refused pointer. One element for the whole page, shown for anything
     carrying data-tip, on hover and on keyboard focus alike. It is placed against the element it
     explains but positioned in the viewport, so a surface that clips cannot cut it in half, and it
     is kept on screen at both edges. */
  var tip = document.createElement('div');
  tip.className = 'tip';
  tip.id = 'tip';
  tip.setAttribute('role', 'tooltip');
  tip.hidden = true;
  document.body.appendChild(tip);

  var margin = 8;
  var described = null;

  /* Keep it on screen: preferred position first, then pulled back inside whichever edge it crosses. */
  function clamp(start, length, available) {
    return Math.max(margin, Math.min(start, available - length - margin));
  }

  function showTip(element) {
    var text = element.getAttribute('data-tip');
    if (!text) { return; }
    tip.textContent = text;
    if (described) { described.removeAttribute('aria-describedby'); }
    element.setAttribute('aria-describedby', tip.id);
    described = element;
    tip.hidden = false;
    var anchor = element.getBoundingClientRect();
    var box = tip.getBoundingClientRect();
    var above = anchor.top - box.height - margin;
    var top = above > margin ? above : anchor.bottom + margin;
    tip.style.left = clamp(anchor.left, box.width, window.innerWidth) + 'px';
    tip.style.top = clamp(top, box.height, window.innerHeight) + 'px';
    tip.setAttribute('data-shown', '');
  }

  function hideTip() {
    if (described) { described.removeAttribute('aria-describedby'); described = null; }
    tip.removeAttribute('data-shown');
    tip.hidden = true;
  }

  document.addEventListener('pointerover', function (event) {
    var element = event.target.closest('[data-tip]');
    if (element) { showTip(element); } else { hideTip(); }
  });
  document.addEventListener('focusin', function (event) {
    var element = event.target.closest('[data-tip]');
    if (element) { showTip(element); }
  });
  document.addEventListener('focusout', hideTip);
  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape') { hideTip(); }
  });
  window.addEventListener('scroll', hideTip, { passive: true });

  /* A selection in live Moon text covers whole signs (#50). A short form is one glyph standing for
     several letters, and browsers ignore the font's ligature carets: Chromium measured on
     2026-11-28 splits the glyph's width evenly between its letters, so a selection that ends inside
     a word cut "about" at 0.4 of a cell. Every glyph is a whole number of 1000-unit cells and the
     font's carets sit on the cell boundaries (sources/gen_fea.py, GDEF), so an edge that falls off
     the cell grid is inside a glyph: it moves outward, letter by letter, until it is back on it. */
  var CELL_TOLERANCE = 0.02;   // a fraction of one cell: sub-pixel rounding, not a glyph inside

  function liveOf(node) {
    var element = node && (node.nodeType === Node.ELEMENT_NODE ? node : node.parentElement);
    return element && element.closest('.live');
  }

  function caretRect(node, offset) {
    var range = document.createRange();
    range.setStart(node, offset);
    range.setEnd(node, offset);
    return range.getBoundingClientRect();
  }

  /* Where the line holding this caret starts: the matching fragment of an inline sample, or the
     content edge of a block one. */
  function lineStart(live, caret) {
    var style = getComputedStyle(live);
    if (style.display === 'inline') {
      var rects = [].slice.call(live.getClientRects());
      var middle = caret.top + caret.height / 2;
      var line = rects.filter(function (r) { return middle >= r.top && middle <= r.bottom; })[0];
      return (line || rects[0]).left;
    }
    return live.getBoundingClientRect().left + live.clientLeft + parseFloat(style.paddingLeft);
  }

  function onGrid(live, node, offset) {
    if (offset <= 0 || offset >= node.length) { return true; }
    var cell = parseFloat(getComputedStyle(live).fontSize);   // one advance is the whole em
    var caret = caretRect(node, offset);
    var cells = (caret.left - lineStart(live, caret)) / cell;
    return Math.abs(cells - Math.round(cells)) <= CELL_TOLERANCE;
  }

  function fontLoaded(live) {
    var style = getComputedStyle(live);
    return !document.fonts || document.fonts.check(style.fontWeight + ' ' + style.fontSize + ' "Moon Uniform"');
  }

  /* Text in another face (the webfont not loaded) has no cell grid, so it is left alone. */
  function snap(node, offset, step) {
    var live = liveOf(node);
    if (!live || node.nodeType !== Node.TEXT_NODE || !fontLoaded(live)) { return offset; }
    while (!onGrid(live, node, offset)) { offset += step; }
    return offset;
  }

  document.addEventListener('selectionchange', function () {
    var selection = document.getSelection();
    if (!selection || selection.rangeCount !== 1 || selection.isCollapsed) { return; }
    var range = selection.getRangeAt(0);
    var start = snap(range.startContainer, range.startOffset, -1);
    var end = snap(range.endContainer, range.endOffset, 1);
    if (start === range.startOffset && end === range.endOffset) { return; }
    var backward = selection.anchorNode === range.endContainer && selection.anchorOffset === range.endOffset;
    if (backward) {
      selection.setBaseAndExtent(range.endContainer, end, range.startContainer, start);
    } else {
      selection.setBaseAndExtent(range.startContainer, start, range.endContainer, end);
    }
  });

  /* Does this browser apply the font's rules? The browser check's probe, shared (#81): each live
     sample is set in one line off screen, beside ten single-cell letters set the same way, and the
     number of cells it takes is compared with the cells the build shaped it in. The browser check
     runs it per case; every page runs it once over its specimens. All copies are laid out before
     any is measured, so the page is laid out once, not once per sample. */
  var TOLERANCE = 0.08;   // a fraction of one Moon cell: sub-pixel rounding, not a substitution

  function offscreen(sample, text) {
    var copy = sample.cloneNode(false);
    copy.style.cssText = sample.style.cssText +
      ';position:absolute;left:-9999px;top:0;display:inline;white-space:pre;font-size:' +
      getComputedStyle(sample).fontSize;
    copy.textContent = text;
    return copy;
  }

  function cellsOf(samples) {
    var copies = samples.map(function (sample) {
      return [offscreen(sample, 'ZZZZZZZZZZ'), offscreen(sample, sample.textContent)];
    });
    var holder = document.createDocumentFragment();
    copies.forEach(function (pair) { holder.appendChild(pair[0]); holder.appendChild(pair[1]); });
    document.body.appendChild(holder);
    var cells = copies.map(function (pair) {
      var unit = pair[0].getBoundingClientRect().width / 10;
      return unit ? pair[1].getBoundingClientRect().width / unit : NaN;
    });
    copies.forEach(function (pair) { pair[0].remove(); pair[1].remove(); });
    return cells;
  }

  /* A fraction of one cell, whatever the length: a short form saves at least one whole cell, so a
     tolerance that grew with the string, as it once did here, let a line of 14 cells set in 15
     pass as the same (#81). */
  function sameCells(yours, ours) {
    return Math.abs(yours - ours) <= TOLERANCE;
  }

  window.moonProbe = { cellsOf: cellsOf, sameCells: sameCells };

  /* The page's specimens are live text with their drawings hidden beside them. Where the webfont
     fails or any specimen sets in a different number of cells than the build shaped, the browser
     is not applying the rules, and every specimen on the page is shown as its drawing instead. */
  var root = document.documentElement;
  var specimens = [].slice.call(document.querySelectorAll('.mn__text'));

  function fontFailed() {
    var failed = false;
    if (document.fonts && document.fonts.forEach) {
      document.fonts.forEach(function (face) {
        if (face.family.replace(/["']/g, '').indexOf('Moon Uniform') === 0 && face.status === 'error') {
          failed = true;
        }
      });
    }
    return failed;
  }

  function settle(applied) {
    root.classList.toggle('moon-drawn', !applied);
    root.classList.remove('moon-wait');
  }

  function probePage() {
    var cells = cellsOf(specimens);
    settle(!fontFailed() && specimens.every(function (text, i) {
      var ours = parseFloat(text.parentNode.getAttribute('data-cells'));
      return isNaN(cells[i]) || sameCells(cells[i], ours);
    }));
  }

  if (specimens.length) {
    root.classList.add('moon-wait');
    if (document.fonts && document.fonts.load) {
      /* Each face the page uses, family and weight, is asked for by name: document.fonts.ready
         alone can resolve before the browser has started fetching a face the page has not laid out
         yet. The family is the computed one, so the Dotty row asks for Moon Uniform Dotty (#86). */
      var faces = {};
      specimens.forEach(function (text) {
        var style = getComputedStyle(text);
        faces[style.fontWeight + ' 16px ' + style.fontFamily] = true;
      });
      Promise.all(Object.keys(faces).map(function (face) {
        return document.fonts.load(face);
      })).then(probePage, function () { settle(false); });
    } else {
      window.addEventListener('load', probePage);
    }
  }

  /* Whether the repository is public and whether there is a release to download are decided when
     the site is built (sources/metadata.py, REPOSITORY_PUBLIC), and the pages arrive with the final
     links already written. Nothing here asks the code host. */

})();


/* The narrow-screen menu.

   The links are in the markup and reachable without this file. All this does is fold them behind a
   button when the bar is too narrow to hold them, and unfold them again when it is not — so a
   reader with no JavaScript keeps every link, and a reader with a phone gets a menu rather than
   two rows of small text.

   The button carries the state in aria-expanded; the nav is hidden with the hidden attribute, which
   takes it out of the accessibility tree as well as out of the layout. Nothing here is decorative:
   Escape closes it, focus returns to the button, and following a link closes it too. */
(function () {
  'use strict';

  var button = document.getElementById('menu-button');
  var nav = document.getElementById('site-nav');
  if (!button || !nav) { return; }

  var narrow = window.matchMedia('(max-width: 63.99rem)');

  function open(state) {
    button.setAttribute('aria-expanded', String(state));
    nav.hidden = !state;
  }

  function apply() {
    if (narrow.matches) {
      button.hidden = false;
      open(false);
    } else {
      button.hidden = true;
      open(true);          // wide: the links are the bar, and the button is gone
    }
  }

  button.addEventListener('click', function () {
    open(button.getAttribute('aria-expanded') !== 'true');
  });

  nav.addEventListener('click', function (event) {
    if (narrow.matches && event.target.closest('a')) { open(false); }
  });

  document.addEventListener('keydown', function (event) {
    if (event.key !== 'Escape' || !narrow.matches) { return; }
    if (button.getAttribute('aria-expanded') !== 'true') { return; }
    open(false);
    button.focus();
  });

  narrow.addEventListener('change', apply);
  apply();
})();
