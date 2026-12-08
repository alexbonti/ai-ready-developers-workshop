/* AI-Ready Developers — deck runtime.
   No dependencies, works from file://. Keys: ←/→ navigate, s notes, o overview,
   f fullscreen, p print/PDF. Interaction slides carry a clickable countdown. */

(() => {
  const stage = document.querySelector('.stage');
  const slides = Array.from(document.querySelectorAll('.slide'));
  if (!stage || slides.length === 0) return;

  const pad = (n) => String(n).padStart(2, '0');
  let index = 0;

  /* ---------- chrome ---------- */

  const notesPanel = document.createElement('div');
  notesPanel.className = 'notes-panel';
  notesPanel.innerHTML = '<span class="k">Speaker notes · s to close</span><div class="notes-body"></div>';

  const overview = document.createElement('div');
  overview.className = 'overview';
  overview.innerHTML = '<h2>Slides — click to jump</h2><div class="grid"></div>';

  document.body.append(notesPanel, overview);

  slides.forEach((slide, i) => {
    const num = slide.querySelector('.top .num');
    if (num) num.textContent = `${pad(i + 1)} / ${pad(slides.length)}`;

    const titleEl = slide.querySelector('h1, h2');
    slide.dataset.title = slide.dataset.title || (titleEl ? titleEl.textContent.trim() : `Slide ${i + 1}`);

    const button = document.createElement('button');
    button.type = 'button';
    if (slide.classList.contains('slide--turn')) button.classList.add('turn');
    button.innerHTML = `<span class="n">${pad(i + 1)}</span>${slide.dataset.title}`;
    button.addEventListener('click', () => { closeOverview(); go(i); });
    overview.querySelector('.grid').append(button);
  });

  /* ---------- fit ---------- */

  function fit() {
    const scale = Math.min(window.innerWidth / 1600, window.innerHeight / 900);
    document.documentElement.style.setProperty('--scale', String(scale));
  }
  window.addEventListener('resize', fit);
  fit();

  /* ---------- timers ---------- */

  let timerId = null;

  function resetTimers() {
    if (timerId) { clearInterval(timerId); timerId = null; }
    document.querySelectorAll('.timer').forEach((button) => {
      button.classList.remove('is-running', 'is-done');
      button.textContent = button.dataset.label || `${button.dataset.seconds}s`;
    });
  }

  document.addEventListener('click', (event) => {
    const button = event.target.closest('.timer');
    if (!button) return;
    if (timerId) { clearInterval(timerId); timerId = null; }
    button.dataset.label = button.dataset.label || button.textContent.trim();
    let remaining = Number(button.dataset.seconds) || 60;
    button.classList.remove('is-done');
    button.classList.add('is-running');
    const render = () => {
      const m = Math.floor(remaining / 60);
      const s = remaining % 60;
      button.textContent = `${m}:${pad(s)}`;
    };
    render();
    timerId = setInterval(() => {
      remaining -= 1;
      if (remaining <= 0) {
        clearInterval(timerId);
        timerId = null;
        button.classList.remove('is-running');
        button.classList.add('is-done');
        button.textContent = 'TIME';
        return;
      }
      render();
    }, 1000);
  });

  /* ---------- navigation ---------- */

  function go(next) {
    const target = Math.max(0, Math.min(slides.length - 1, next));
    if (target === index && slides[index].classList.contains('is-active')) return;
    slides[index].classList.remove('is-active');
    index = target;
    slides[index].classList.add('is-active');
    resetTimers();
    history.replaceState(null, '', `#${index + 1}`);
    if (notesPanel.classList.contains('is-open')) renderNotes();
  }

  // Past the last slide, a deck may hand off to the next one: <body data-next="session-1.html">.
  function advance() {
    if (index === slides.length - 1 && document.body.dataset.next) {
      location.href = document.body.dataset.next;
      return;
    }
    go(index + 1);
  }

  function renderNotes() {
    const source = slides[index].querySelector('.notes');
    notesPanel.querySelector('.notes-body').textContent = source
      ? source.textContent.replace(/\s+/g, ' ').trim()
      : 'No notes for this slide.';
  }

  function openOverview() {
    overview.classList.add('is-open');
  }
  function closeOverview() {
    overview.classList.remove('is-open');
  }

  document.addEventListener('keydown', (event) => {
    if (event.metaKey || event.ctrlKey || event.altKey) return;
    const key = event.key;

    if (key === 'ArrowRight' || key === 'ArrowDown' || key === 'PageDown' || key === ' ') {
      event.preventDefault();
      advance();
    } else if (key === 'ArrowLeft' || key === 'ArrowUp' || key === 'PageUp') {
      event.preventDefault();
      go(index - 1);
    } else if (key === 'Home') {
      event.preventDefault();
      go(0);
    } else if (key === 'End') {
      event.preventDefault();
      go(slides.length - 1);
    } else if (key === 's' || key === 'S') {
      notesPanel.classList.toggle('is-open');
      if (notesPanel.classList.contains('is-open')) renderNotes();
    } else if (key === 'o' || key === 'O') {
      overview.classList.contains('is-open') ? closeOverview() : openOverview();
    } else if (key === 'f' || key === 'F') {
      if (!document.fullscreenElement) document.documentElement.requestFullscreen?.();
      else document.exitFullscreen?.();
    } else if (key === 'p' || key === 'P') {
      window.print();
    } else if (key === 'Escape') {
      closeOverview();
      notesPanel.classList.remove('is-open');
    }
  });

  /* click anywhere on the left/right quarter to navigate (optional, pointer only) */
  document.addEventListener('click', (event) => {
    if (event.target.closest('.timer, .overview, .notes-panel, a, button')) return;
    if (event.clientX > window.innerWidth * 0.85) advance();
    if (event.clientX < window.innerWidth * 0.15) go(index - 1);
  });

  /* ---------- start ---------- */

  const fromHash = Number(String(location.hash).replace('#', ''));
  index = Number.isFinite(fromHash) && fromHash >= 1 ? Math.min(fromHash - 1, slides.length - 1) : 0;
  slides.forEach((slide, i) => slide.classList.toggle('is-active', i === index));

  // Typing #N in the address bar jumps to slide N without a reload.
  window.addEventListener('hashchange', () => {
    const n = Number(String(location.hash).replace('#', ''));
    if (Number.isInteger(n) && n >= 1) go(n - 1);
  });
})();
