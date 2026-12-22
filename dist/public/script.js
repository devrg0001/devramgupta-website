(function () {
  var bar = document.getElementById('bar');
  var doc = document.documentElement;
  var frame = false;

  function progressBar() {
    if (!bar) return;
    var max = doc.scrollHeight - window.innerHeight;
    var pct = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    bar.style.width = (pct * 100).toFixed(2) + '%';
  }

  /* the record — cards arrive as they enter, the rail lights as you scroll */

  var trail = document.querySelector('.trail');
  var rail = document.querySelector('.trail-rail');
  var prog = document.querySelector('.trail-prog');
  var items = trail ? Array.prototype.slice.call(trail.querySelectorAll('.trail-item')) : [];
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (items.length) {
    if (reduced || !('IntersectionObserver' in window)) {
      items.forEach(function (el) { el.classList.add('in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('in');
            io.unobserve(entry.target);
          }
        });
      }, { rootMargin: '0px 0px -12% 0px', threshold: 0.2 });

      items.forEach(function (el) { io.observe(el); });
    }
  }

  function fill() {
    if (!rail || !prog) return;
    if (reduced) {
      prog.style.transform = 'scaleY(1)';
      return;
    }
    var r = rail.getBoundingClientRect();
    var lit = window.innerHeight * 0.68;
    var p = (lit - r.top) / Math.max(1, r.height);
    if (window.scrollY + window.innerHeight >= doc.scrollHeight - 4) p = 1;
    prog.style.transform = 'scaleY(' + Math.max(0, Math.min(1, p)).toFixed(4) + ')';
  }

  function update() {
    progressBar();
    fill();
    frame = false;
  }

  function onScroll() {
    if (frame) return;
    frame = true;
    window.requestAnimationFrame(update);
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll, { passive: true });
  update();
})();
