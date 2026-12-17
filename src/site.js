const menu = document.querySelector('.menu');
document.addEventListener('click', event => {
  if (menu && !menu.contains(event.target)) menu.open = false;
});
document.addEventListener('keydown', event => {
  if (menu && menu.open && event.key === 'Escape') {
    menu.open = false;
    menu.querySelector('summary').focus();
  }
});

// Product carousel: swipe on phones, arrows/dots/keys on desktop.
const carousel = document.querySelector('.carousel');
if (carousel) {
  const track = carousel.querySelector('.track');
  const slides = [...track.children];
  const dots = carousel.querySelector('.dots');
  const go = i => {
    i = Math.max(0, Math.min(slides.length - 1, i));
    track.scrollTo({left: i * track.clientWidth, behavior: 'smooth'});
  };
  slides.forEach((slide, i) => {
    const dot = document.createElement('button');
    dot.type = 'button';
    dot.setAttribute('aria-label', `Photo ${i + 1} of ${slides.length}`);
    dot.addEventListener('click', () => go(i));
    dots.append(dot);
  });
  const current = () => Math.round(track.scrollLeft / track.clientWidth);
  const mark = () => {
    const i = current();
    [...dots.children].forEach((d, k) => d.setAttribute('aria-current', k === i));
    slides.forEach((s, k) => { if (Math.abs(k - i) <= 1) s.loading = 'eager'; });
  };
  track.addEventListener('scroll', () => requestAnimationFrame(mark), {passive: true});
  carousel.querySelector('.prev').addEventListener('click', () => go(current() - 1));
  carousel.querySelector('.next').addEventListener('click', () => go(current() + 1));
  track.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight') { e.preventDefault(); go(current() + 1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); go(current() - 1); }
  });
  mark();
}

// Bundle picker: show what you get and point the button at the right checkout.
const bundles = document.querySelectorAll('.bundle input');
if (bundles.length) {
  const cta = document.getElementById('cta');
  const pick = input => {
    cta.href = input.dataset.link;
    cta.textContent = input.dataset.label;
    document.querySelectorAll('.detail').forEach(d => { d.hidden = d.dataset.for !== input.value; });
  };
  bundles.forEach(input => input.addEventListener('change', () => pick(input)));
  pick([...bundles].find(i => i.checked) || bundles[0]);

  const bar = document.querySelector('.bar');
  if (bar && 'IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      bar.hidden = entry.isIntersecting || entry.boundingClientRect.top < 0 && entry.boundingClientRect.bottom > 0;
    }).observe(cta);
  }
}

// Creator videos: play only while on screen; tap to pause/play.
const reels = document.querySelectorAll('.reels video');
if (reels.length) {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const paused = new WeakSet();
  for (const video of reels) {
    if (still) video.controls = true;
    video.addEventListener('click', () => {
      if (still) return;
      if (video.paused) { paused.delete(video); video.play(); } else { paused.add(video); video.pause(); }
    });
  }
  if (!still && 'IntersectionObserver' in window) {
    const watch = new IntersectionObserver(entries => {
      for (const {target, isIntersecting} of entries) {
        if (isIntersecting && !paused.has(target)) target.play().catch(() => {});
        else target.pause();
      }
    }, {threshold: 0.5});
    reels.forEach(video => watch.observe(video));
  }
}
