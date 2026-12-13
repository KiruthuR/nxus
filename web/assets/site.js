/* nxus — optional enhancements.
   Everything here degrades: without JavaScript the pages render and all
   navigation works. No modules, no fetch, no external code. */
(function () {
  'use strict';

  var root = document.documentElement;
  root.classList.add('js');

  function schedule(fn) {
    var queued = false;
    return function () {
      if (queued) {
        return;
      }
      queued = true;
      window.requestAnimationFrame(function () {
        queued = false;
        fn();
      });
    };
  }

  /* Reading progress: only shown when #progress-bar exists. */
  var bar = document.getElementById('progress-bar');
  if (bar) {
    var updateProgress = function () {
      var doc = document.documentElement;
      var scrollTop = window.scrollY || doc.scrollTop || 0;
      var max = doc.scrollHeight - doc.clientHeight;
      var ratio = max > 0 ? scrollTop / max : 0;
      if (ratio < 0) {
        ratio = 0;
      } else if (ratio > 1) {
        ratio = 1;
      }
      bar.style.width = (ratio * 100).toFixed(2) + '%';
    };
    window.addEventListener('scroll', schedule(updateProgress), { passive: true });
    window.addEventListener('resize', schedule(updateProgress), { passive: true });
    updateProgress();
  }

  /* Table of contents: mark the section currently being read.
     Works only on the method page, where the list exists. */
  var tocLinks = Array.prototype.slice.call(
    document.querySelectorAll('.doc-toc a[href^="#"]')
  );

  if (tocLinks.length) {
    var targets = tocLinks.map(function (link) {
      return document.getElementById(link.getAttribute('href').slice(1));
    });

    var markCurrent = function () {
      var current = null;
      for (var i = 0; i < targets.length; i += 1) {
        if (targets[i] && targets[i].getBoundingClientRect().top <= 140) {
          current = tocLinks[i];
        }
      }
      for (var j = 0; j < tocLinks.length; j += 1) {
        if (tocLinks[j] === current) {
          tocLinks[j].setAttribute('aria-current', 'location');
        } else {
          tocLinks[j].removeAttribute('aria-current');
        }
      }
    };

    window.addEventListener('scroll', schedule(markCurrent), { passive: true });
    window.addEventListener('resize', schedule(markCurrent), { passive: true });
    markCurrent();
  }
}());
