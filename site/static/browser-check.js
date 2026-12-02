/* Sets every case twice — once by this browser with the live webfont, once from the outline drawn
   when the page was built — and reports where the two disagree. */
(function () {
  'use strict';

  function mark(block, matched) {
    var pill = block.querySelector('.pill');
    pill.textContent = matched ? 'Match' : 'Differs';
    pill.className = 'pill ' + (matched ? 'pill--on' : 'pill--off');
    block.setAttribute('data-state', matched ? 'same' : 'differs');
  }

  function run() {
    var blocks = [].slice.call(document.querySelectorAll('.case')).filter(function (block) {
      return block.querySelector('.live') && block.querySelector('.mn');
    });
    // The shared probe in site.js, measured in one pass over every case.
    var cells = window.moonProbe.cellsOf(blocks.map(function (block) {
      return block.querySelector('.live');
    }));
    var matched = 0;
    var checked = 0;

    blocks.forEach(function (block, i) {
      if (isNaN(cells[i])) { return; }
      var ours = parseFloat(block.querySelector('.mn').getAttribute('data-cells'));
      var same = window.moonProbe.sameCells(cells[i], ours);

      mark(block, same);
      checked += 1;
      if (same) { matched += 1; }
    });

    report(matched, checked);
  }

  function report(matched, checked) {
    var panel = document.getElementById('verdict');
    var line = document.getElementById('verdict-line');
    var detail = document.getElementById('verdict-detail');

    panel.setAttribute('data-result',
      !checked ? 'none' : (matched === checked ? 'all' : 'some'));

    if (!checked) {
      line.textContent = 'The webfont did not load.';
      detail.textContent = 'Nothing could be compared. The drawn rendering below is not affected: ' +
        'it is an outline.';
    } else if (matched === checked) {
      line.textContent = 'Everything matches. Your browser applies every rule in this font.';
      detail.textContent = 'All ' + checked + ' cases set in the same number of Moon cells as the ' +
        'drawn outline.';
    } else {
      line.textContent = matched + ' of ' + checked + ' cases match.';
      detail.textContent = 'The cases marked "differs" are set differently here than the font ' +
        'specifies. That is a limit of the browser, not a fault in the font.';
    }
    document.getElementById('agent').textContent = navigator.userAgent;
  }

  // A row that scrolls sideways is marked while more of it lies to the right, so the stylesheet can
  // fade its edge; at the end of its scroll, or with nothing to scroll, the mark goes (#77).
  function markMore(box) {
    var more = box.scrollWidth - box.clientWidth - box.scrollLeft > 1;
    if (more) { box.setAttribute('data-more', ''); } else { box.removeAttribute('data-more'); }
  }

  function watchRows() {
    var boxes = document.querySelectorAll('.rows');
    Array.prototype.forEach.call(boxes, function (box) {
      markMore(box);
      box.addEventListener('scroll', function () { markMore(box); }, { passive: true });
    });
    window.addEventListener('resize', function () {
      Array.prototype.forEach.call(boxes, markMore);
    });
  }

  watchRows();
  // Measured again once the webfont is in: the «Yours» row is set in it, so its width before then
  // is the fallback font's (#79).
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(function () {
      Array.prototype.forEach.call(document.querySelectorAll('.rows'), markMore);
    });
  }

  if (document.fonts && document.fonts.ready) { document.fonts.ready.then(run); }
  else { window.addEventListener('load', run); }
})();
