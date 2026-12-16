/* nxus theme: light Field is the default; dark Instrument is the alternative.
   No external dependency; safe in file:// and when storage is unavailable. */
(function () {
  "use strict";
  var KEY = "nxus-theme";
  var root = document.documentElement;
  var saved = null;

  root.classList.add("js");

  try { saved = window.localStorage.getItem(KEY); } catch (e) { saved = null; }
  if (saved !== "dark" && saved !== "light") { saved = "light"; }
  root.setAttribute("data-theme", saved);

  function labelFor(theme) {
    return theme === "dark" ? "Field" : "Instrument";
  }

  function apply(theme, persist) {
    root.setAttribute("data-theme", theme);
    if (persist) {
      try { window.localStorage.setItem(KEY, theme); } catch (e) {}
    }
    var buttons = document.querySelectorAll("[data-theme-toggle]");
    for (var i = 0; i < buttons.length; i++) {
      var button = buttons[i];
      var next = theme === "dark" ? "light" : "dark";
      button.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
      button.setAttribute("aria-label", next === "dark" ? "Switch to Instrument dark mode" : "Switch to Field light mode");
      button.setAttribute("title", next === "dark" ? "Switch to Instrument dark mode" : "Switch to Field light mode");
      var text = button.querySelector(".theme-toggle__label");
      if (text) { text.textContent = labelFor(theme); }
    }
  }

  apply(saved, false);

  document.addEventListener("DOMContentLoaded", function () {
    var buttons = document.querySelectorAll("[data-theme-toggle]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener("click", function () {
        var current = root.getAttribute("data-theme") === "dark" ? "dark" : "light";
        apply(current === "dark" ? "light" : "dark", true);
      });
    }
    apply(root.getAttribute("data-theme") === "dark" ? "dark" : "light", false);
  });
})();
