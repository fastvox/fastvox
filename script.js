/* ───────────────────────────────────────────────────────────────────
   SharkWrap™ — micro-interactions
   - Reveal-on-scroll
   - Cursor-proximity tilt (no circles, no cursor follower)
   - Magnetic primary CTAs
   - Subtle parallax on hero background
─────────────────────────────────────────────────────────────────── */

(() => {
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isTouch = matchMedia('(hover: none)').matches;

  /* ── 1. Reveal on scroll ────────────────────────────────────────── */
  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (e.isIntersecting) {
        e.target.classList.add('in');
        io.unobserve(e.target);
      }
    }
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

  document.querySelectorAll('[data-card]').forEach((el, i) => {
    el.style.transitionDelay = `${Math.min(i * 60, 240)}ms`;
    io.observe(el);
  });

  if (reduceMotion || isTouch) return;

  /* ── 2. Cursor-proximity tilt on [data-tilt] elements ───────────── */
  /* Element rotates very subtly toward the cursor when it's near.
     No cursor visualisation, no circle — just object response.      */
  const tiltEls = [...document.querySelectorAll('[data-tilt]')];
  const tiltState = new WeakMap();

  tiltEls.forEach((el) => tiltState.set(el, { rx: 0, ry: 0, tx: 0, ty: 0 }));

  const PROX_RADIUS = 360; // px — how close cursor needs to be to influence
  const MAX_TILT    = 5;   // degrees, very subtle
  const MAX_SHIFT   = 6;   // px translate

  let mouseX = -9999, mouseY = -9999;

  window.addEventListener('mousemove', (e) => {
    mouseX = e.clientX;
    mouseY = e.clientY;
  }, { passive: true });

  function tick() {
    for (const el of tiltEls) {
      const r = el.getBoundingClientRect();
      const cx = r.left + r.width / 2;
      const cy = r.top  + r.height / 2;
      const dx = mouseX - cx;
      const dy = mouseY - cy;
      const dist = Math.hypot(dx, dy);
      const s = tiltState.get(el);

      let targetRx = 0, targetRy = 0, targetTx = 0, targetTy = 0;
      if (dist < PROX_RADIUS) {
        const k = 1 - dist / PROX_RADIUS;            // 0..1, closer = stronger
        const nx = dx / PROX_RADIUS;                  // -1..1
        const ny = dy / PROX_RADIUS;
        targetRy =  nx * MAX_TILT * k;
        targetRx = -ny * MAX_TILT * k;
        targetTx =  nx * MAX_SHIFT * k;
        targetTy =  ny * MAX_SHIFT * k;
      }

      // ease toward target
      s.rx += (targetRx - s.rx) * 0.12;
      s.ry += (targetRy - s.ry) * 0.12;
      s.tx += (targetTx - s.tx) * 0.12;
      s.ty += (targetTy - s.ty) * 0.12;

      el.style.transform =
        `perspective(900px) rotateX(${s.rx.toFixed(2)}deg) rotateY(${s.ry.toFixed(2)}deg) translate3d(${s.tx.toFixed(2)}px,${s.ty.toFixed(2)}px,0)`;
    }
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);

  /* ── 3. Magnetic CTA buttons ────────────────────────────────────── */
  document.querySelectorAll('[data-magnet]').forEach((btn) => {
    btn.addEventListener('mousemove', (e) => {
      const r = btn.getBoundingClientRect();
      const dx = (e.clientX - (r.left + r.width / 2)) / r.width;
      const dy = (e.clientY - (r.top + r.height / 2)) / r.height;
      btn.style.transform = `translate(${dx * 8}px, ${dy * 6}px)`;
    });
    btn.addEventListener('mouseleave', () => {
      btn.style.transform = '';
    });
  });

  /* ── 4. Subtle parallax on hero glow ────────────────────────────── */
  const heroBg = document.querySelector('.hero__bg');
  if (heroBg) {
    window.addEventListener('scroll', () => {
      const y = Math.min(window.scrollY, 600);
      heroBg.style.transform = `translateY(${y * 0.15}px)`;
    }, { passive: true });
  }
})();
