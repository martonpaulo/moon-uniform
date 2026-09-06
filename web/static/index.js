/* The type tester: the one part of this page that uses the live webfont, and the check that says
   whether the reader's browser actually applied the rules. */
(function () {
  'use strict';

  var body = document.body;
  var input = document.getElementById('input');
  var output = document.getElementById('output');
  var size = document.getElementById('size');
  var weight = document.getElementById('weight');
  var raised = document.getElementById('raised');
  var warning = document.getElementById('warning');
  var levels = [].slice.call(document.querySelectorAll('input[name="level"]'));

  function chosenLevel() {
    var chosen = '';
    levels.forEach(function (radio) { if (radio.checked) { chosen = radio.value; } });
    return chosen;
  }

  function render() {
    var level = chosenLevel();
    output.className = 'live' + (level ? ' ' + level : '');
    output.textContent = input.value;
    output.style.fontSize = size.value + 'px';
    output.style.fontWeight = weight.value;
  }

  input.addEventListener('input', render);
  size.addEventListener('input', render);
  weight.addEventListener('change', render);
  levels.forEach(function (radio) { radio.addEventListener('change', render); });
  raised.addEventListener('change', function () {
    body.classList.toggle('is-raised', raised.checked);
  });

  // A narrow screen starts smaller: 48 px fills it with two words.
  if (window.matchMedia('(max-width: 40rem)').matches) { size.value = '32'; }
  render();

  /* Does this browser apply the rules? Measure it rather than assume: "the" is one Moon cell when
     the short form fires and three when it does not. Saying so is better than letting a reader
     conclude that the font is broken. */
  function measureWidth(probe, text) {
    probe.textContent = text;
    return probe.getBoundingClientRect().width;
  }

  function inspect() {
    var probe = document.createElement('span');
    probe.className = 'live';
    probe.lang = 'en';
    probe.style.cssText = 'position:absolute;left:-9999px;top:0;white-space:pre;font-size:100px';
    body.appendChild(probe);
    var oneCell = measureWidth(probe, 'Z');
    var shortened = measureWidth(probe, 'the');
    probe.remove();

    var loaded = !document.fonts || document.fonts.check('100px "Moon Uniform"');
    if (!loaded || !oneCell) {
      warning.textContent = 'The webfont did not load here, so this box is showing another face. ' +
        'Everything else on the page is a drawing and is not affected.';
      warning.classList.add('is-on');
    } else if (shortened > oneCell * 1.6) {
      warning.textContent = 'This browser did not apply the short forms: it is setting the letters ' +
        'one by one. That is a limit of the browser, not a fault in the font. The specimens below ' +
        'are drawn from the font and show what the rules produce.';
      warning.classList.add('is-on');
    }
  }

  if (document.fonts && document.fonts.ready) { document.fonts.ready.then(inspect); }
  else { window.addEventListener('load', inspect); }
})();
