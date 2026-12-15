const menu = document.querySelector('.menu');
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) menu.open = false;
});
document.addEventListener('keydown', event => {
  if (menu.open && event.key === 'Escape') {
    menu.open = false;
    menu.querySelector('summary').focus();
  }
});

const gallery = document.querySelector('.gallery');
if (gallery) {
  const [main, ...thumbnails] = gallery.children;
  for (const thumb of thumbnails) {
    thumb.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey) return;
      event.preventDefault();
      const previous = main.firstElementChild;
      main.append(thumb.firstElementChild);
      thumb.append(previous);
      main.firstElementChild.loading = 'eager';
      main.href = main.firstElementChild.src;
      thumb.href = previous.src;
    });
  }
  const bar = document.querySelector('.bar');
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      bar.hidden = entry.isIntersecting;
    }).observe(document.querySelector('.tier'));
  }
}

// Mobile: pin the product photo under the header and shrink it while scrolling the buy section.
const pin = document.querySelector('.shop .gallery');
if (pin && 'IntersectionObserver' in window) {
  const mobile = matchMedia('(max-width:759px)');
  const header = document.querySelector('header');
  const sentinel = document.createElement('div');
  pin.before(sentinel);
  let observer;
  const setStuck = stuck => {
    if (stuck === pin.classList.contains('stuck')) return;
    const before = pin.offsetHeight;
    pin.classList.toggle('stuck', stuck);
    // keep the page from jumping: reserve the space the photo gave up
    pin.style.marginBottom = stuck ? Math.max(0, before - pin.offsetHeight) + 'px' : '';
  };
  const arm = () => {
    if (observer) observer.disconnect();
    setStuck(false);
    if (!mobile.matches) return;
    const hh = header.offsetHeight;
    document.documentElement.style.setProperty('--hh', hh + 'px');
    observer = new IntersectionObserver(([entry]) => {
      setStuck(!entry.isIntersecting && entry.boundingClientRect.top < hh);
    }, {rootMargin: `-${hh}px 0px 0px 0px`});
    observer.observe(sentinel);
  };
  arm();
  mobile.addEventListener('change', arm);
}

// See it in action: play product videos only while on screen; tap to pause/play.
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
