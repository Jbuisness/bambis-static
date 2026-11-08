// Shop gallery thumbnails
document.querySelectorAll('[data-gallery]').forEach(function (g) {
  var imgs = g.querySelectorAll('.bshop__main img');
  var thumbs = g.querySelector('.bshop__thumbs');
  imgs.forEach(function (img, i) {
    var b = document.createElement('button');
    b.type = 'button';
    b.setAttribute('aria-label', 'Show photo ' + (i + 1));
    b.innerHTML = '<img src="' + img.getAttribute('src') + '" alt="" loading="lazy">';
    b.addEventListener('click', function () { show(i); });
    thumbs.appendChild(b);
  });
  function show(i) {
    imgs.forEach(function (im, j) { im.classList.toggle('is-active', i === j); });
    thumbs.querySelectorAll('button').forEach(function (b, j) { b.setAttribute('aria-current', i === j); });
  }
  if (imgs.length) show(0);
});

// Checkout links not configured yet → disable instead of linking to "#"
document.querySelectorAll('.btier').forEach(function (a) {
  if (a.getAttribute('href') === '#') {
    a.classList.add('is-disabled');
    var go = a.querySelector('.btier__go');
    if (go) go.textContent = 'Checkout coming soon';
  }
});

// Close mobile menu after picking a link
document.querySelectorAll('.bs-header__menu a').forEach(function (a) {
  a.addEventListener('click', function () { a.closest('details').removeAttribute('open'); });
});
