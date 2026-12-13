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
