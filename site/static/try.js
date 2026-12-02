/* The type tester: live text in the webfont, and the check that says whether the reader's browser
   actually applied the rules. The Try it page and the front page both run it (#86). Each control is
   optional: the Try it page has a size, a weight menu and Raised; the front page has a weight
   switch and a two-level switch, and sizes its line in its stylesheet. */
(function () {
  'use strict';

  var body = document.body;
  var input = document.getElementById('input');
  var output = document.getElementById('output');
  var size = document.getElementById('size');
  var weight = document.getElementById('weight');
  var raised = document.getElementById('raised');
  var warning = document.getElementById('warning');
  if (!input || !output) { return; }
  var radios = [].slice.call(document.querySelectorAll('input[name="level"], input[name="weight"]'));
  var alternates = [].slice.call(document.querySelectorAll('input[name="alternate"]'));
  // Each level's class to the features it sets, written by the build from the same table (#95).
  var levels = JSON.parse(output.getAttribute('data-levels') || '{}');

  function chosen(name) {
    var value = '';
    radios.forEach(function (radio) {
      if (radio.name === name && radio.checked) { value = radio.value; }
    });
    return value;
  }

  function render() {
    var level = chosen('level');
    output.className = output.className.replace(/\s*\b(g1927|g1|ghalf)\b/g, '') +
      (level ? ' ' + level : '');
    output.textContent = input.value;
    if (size) { output.style.fontSize = size.value + 'px'; }
    // A stylistic set turned on is written with the level's own features, since an inline value
    // replaces the class's; with none on, the class sets the level alone.
    var sets = alternates.filter(function (box) { return box.checked; })
      .map(function (box) { return '"' + box.value + '" 1'; });
    output.style.fontFeatureSettings = sets.length
      ? [levels[level]].concat(sets).filter(Boolean).join(', ') : '';
    var w = weight ? weight.value : chosen('weight');
    // Dotty is a family of its own with one style, not a weight of Moon Uniform.
    var option = weight ? weight.options[weight.selectedIndex] : null;
    var family = option ? option.getAttribute('data-family') : null;
    output.style.fontFamily = family ? '"' + family + '"' : '';
    if (family) { output.style.fontWeight = '400'; } else if (w) { output.style.fontWeight = w; }
  }

  input.addEventListener('input', render);
  if (size) { size.addEventListener('change', render); }
  if (weight) { weight.addEventListener('change', render); }
  radios.forEach(function (radio) { radio.addEventListener('change', render); });
  alternates.forEach(function (box) { box.addEventListener('change', render); });
  if (raised) {
    raised.addEventListener('change', function () {
      body.classList.toggle('is-raised', raised.checked);
    });
  }

  // A narrow screen starts smaller: the default fills it with two words.
  if (size && window.matchMedia('(max-width: 40rem)').matches) { size.value = '32'; }
  render();

  /* Does this browser apply the rules? Measure it rather than assume: "the" is one Moon cell when
     the short form fires and three when it does not. Saying so is better than letting a reader
     conclude that the font is broken. */
  function measureWidth(probe, text) {
    probe.textContent = text;
    return probe.getBoundingClientRect().width;
  }

  function inspect() {
    if (!warning) { return; }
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
