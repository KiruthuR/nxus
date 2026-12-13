(() => {
  const slides = Array.from(document.querySelectorAll("[data-slide]"));
  const count = document.getElementById("slide-count");
  const fill = document.getElementById("progress-fill");
  const previous = document.getElementById("prev-slide");
  const next = document.getElementById("next-slide");
  if (!slides.length || !count || !fill) return;

  let current = 0;

  function showSlide(index, updateHash = true) {
    current = Math.max(0, Math.min(slides.length - 1, index));
    slides.forEach((slide, position) => {
      const active = position === current;
      slide.classList.toggle("is-active", active);
      slide.setAttribute("aria-hidden", String(!active));
      if (active) slide.removeAttribute("inert");
      else slide.setAttribute("inert", "");
    });
    const humanIndex = current + 1;
    count.textContent = `${String(humanIndex).padStart(2, "0")} / ${String(slides.length).padStart(2, "0")}`;
    fill.style.width = `${(humanIndex / slides.length) * 100}%`;
    previous.disabled = current === 0;
    next.disabled = current === slides.length - 1;
    if (updateHash) history.replaceState(null, "", `#slide-${humanIndex}`);
  }

  function fromHash() {
    const match = window.location.hash.match(/slide-(\d+)/);
    showSlide(match ? Number(match[1]) - 1 : 0, false);
  }

  previous.addEventListener("click", () => showSlide(current - 1));
  next.addEventListener("click", () => showSlide(current + 1));
  window.addEventListener("hashchange", fromHash);
  window.addEventListener("keydown", (event) => {
    if (event.altKey || event.ctrlKey || event.metaKey) return;
    if (["ArrowRight", "PageDown", " "].includes(event.key)) {
      event.preventDefault();
      showSlide(current + 1);
    } else if (["ArrowLeft", "PageUp"].includes(event.key)) {
      event.preventDefault();
      showSlide(current - 1);
    } else if (event.key === "Home") {
      showSlide(0);
    } else if (event.key === "End") {
      showSlide(slides.length - 1);
    }
  });

  fromHash();
})();
