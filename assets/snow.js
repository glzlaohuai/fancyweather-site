// Gentle snowfall behind the page. The cursor nudges nearby flakes, as in the app.
// Disabled for prefers-reduced-motion; paused while the tab is hidden.
(function () {
  var canvas = document.getElementById('snow');
  if (!canvas || !canvas.getContext) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var ctx = canvas.getContext('2d');
  var dpr = Math.min(window.devicePixelRatio || 1, 2);
  var w = 0, h = 0, flakes = [], mouse = { x: -1e4, y: -1e4, vx: 0, vy: 0 }, last = 0, running = true;

  function resize() {
    w = window.innerWidth; h = window.innerHeight;
    canvas.width = w * dpr; canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var target = Math.round(Math.min(160, w * h / 9000));
    while (flakes.length < target) flakes.push(make(Math.random() * h));
    flakes.length = target;
  }
  function make(y) {
    var r = Math.random();
    return { x: Math.random() * w, y: y, r: .7 + r * r * 2.3, vy: 14 + r * 34, vx: 0, ph: Math.random() * 6.28, a: .35 + r * .55 };
  }
  function step(t) {
    if (!running) return;
    var dt = Math.min(.05, (t - last) / 1000 || 0); last = t;
    ctx.clearRect(0, 0, w, h);
    var wind = Math.sin(t / 6000) * 10;
    for (var i = 0; i < flakes.length; i++) {
      var f = flakes[i];
      var dx = f.x - mouse.x, dy = f.y - mouse.y, d2 = dx * dx + dy * dy;
      if (d2 < 6400) { var k = (1 - d2 / 6400) * 0.08; f.vx += mouse.vx * k + dx * k * .4; }
      f.vx *= .96;
      f.ph += dt * 1.2;
      f.x += (f.vx + wind + Math.sin(f.ph) * 8 * f.r / 3) * dt;
      f.y += f.vy * dt;
      if (f.y > h + 4) { flakes[i] = make(-4); continue; }
      if (f.x < -4) f.x += w + 8; else if (f.x > w + 4) f.x -= w + 8;
      ctx.globalAlpha = f.a;
      ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, 6.283); ctx.fillStyle = '#fff'; ctx.fill();
    }
    mouse.vx *= .85; mouse.vy *= .85;
    requestAnimationFrame(step);
  }
  window.addEventListener('resize', resize);
  window.addEventListener('pointermove', function (ev) {
    mouse.vx = (ev.clientX - mouse.x) * 2; mouse.vy = ev.clientY - mouse.y;
    if (Math.abs(mouse.vx) > 400) mouse.vx = 0;
    mouse.x = ev.clientX; mouse.y = ev.clientY;
  }, { passive: true });
  document.addEventListener('visibilitychange', function () {
    running = !document.hidden;
    if (running) { last = performance.now(); requestAnimationFrame(step); }
  });
  resize();
  requestAnimationFrame(step);
})();
