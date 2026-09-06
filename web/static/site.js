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

  /* Links into the repository, which is still private.
   *
   * The page is public and the repository is not, so every address that points into it is written
   * as a held-back link: the reader is told it is not public rather than sent to a 404. The state
   * is not a build-time decision, because the repository becoming public is not a build: it is a
   * setting the author changes, and the site has to follow it on its own. So the page asks the code
   * host once — a public repository answers, a private one is indistinguishable from one that does
   * not exist — and promotes every held link if the answer is yes. The same call decides whether
   * there is a release to download.
   *
   * The answer is kept for the tab, so this costs one request per visit. If the request fails, for
   * any reason at all, the links stay held: the wrong way to be wrong here is to send a reader to a
   * page that is not there. */
  var repository = document.documentElement.getAttribute('data-repo');
  var held = document.querySelectorAll('.held');
  var download = document.querySelector('.cta[aria-disabled]');

  /* The button becomes a real one, and the sentence explaining that there is nothing to download
     goes with it. The link is built as an element rather than as a string of HTML: the address
     comes back over the network, and an address that arrives over the network is never written
     into the page as markup. */
  function release(url) {
    if (!download) { return; }
    var link = document.createElement('a');
    link.className = 'cta';
    link.href = url;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    link.textContent = 'Download the fonts';
    var explanation = download.parentElement.querySelector('p');
    if (explanation) { explanation.remove(); }
    download.replaceWith(link);
  }

  function publish() {
    held.forEach(function (span) {
      var link = document.createElement('a');
      link.href = span.getAttribute('data-href');
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      link.textContent = span.textContent;
      span.replaceWith(link);
    });
  }

  function ask() {
    var api = 'https://api.github.com/repos/' + repository;
    return fetch(api).then(function (response) {
      if (!response.ok) { return null; }
      return fetch(api + '/releases/latest').then(function (r) {
        return r.ok ? r.json().then(function (j) { return j.html_url || ''; }) : '';
      });
    });
  }

  if (repository && (held.length || download)) {
    var remembered = null;
    try { remembered = window.sessionStorage.getItem('repo-public'); } catch (e) { remembered = null; }

    var act = function (latest) {
      if (latest === null) { return; }
      publish();
      if (latest) { release(latest); }
    };

    if (remembered !== null) {
      act(remembered === 'private' ? null : remembered);
    } else {
      ask().then(function (latest) {
        try {
          window.sessionStorage.setItem('repo-public', latest === null ? 'private' : latest);
        } catch (e) { /* a browser that stores nothing simply asks again next time */ }
        act(latest);
      }).catch(function () { /* offline, blocked, or rate-limited: the links stay held */ });
    }
  }

})();
