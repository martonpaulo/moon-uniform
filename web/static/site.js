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

  document.querySelectorAll('.ch[data-char]').forEach(function (cell) {
    cell.addEventListener('click', function () { copy(cell.getAttribute('data-char'), cell); });
  });
})();
