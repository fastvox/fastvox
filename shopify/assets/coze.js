/* COZE — interaction layer
   - Button cursor-following glow (no circle around the cursor, just inside-button glow)
   - Card cursor-proximity sheen + subtle lift toward nearest pointer
   - Scroll reveal
   - Countdown timer
   - Sticky buy bar visibility */

(() => {
  const root = document.querySelector('.coze');
  if (!root) return;

  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ── 1. Button cursor glow ──────────────────────────────────────── */
  root.querySelectorAll('.coze-btn').forEach((btn) => {
    btn.addEventListener('pointermove', (e) => {
      const r = btn.getBoundingClientRect();
      const x = ((e.clientX - r.left) / r.width) * 100;
      const y = ((e.clientY - r.top) / r.height) * 100;
      btn.style.setProperty('--mx', `${x}%`);
      btn.style.setProperty('--my', `${y}%`);
    });
  });

  /* ── 2. Card cursor-proximity sheen + lift ──────────────────────── */
  const cards = root.querySelectorAll('.coze-card');
  if (cards.length && !prefersReduced) {
    let raf = 0;
    let mx = -9999, my = -9999;

    window.addEventListener('pointermove', (e) => {
      mx = e.clientX;
      my = e.clientY;
      if (!raf) raf = requestAnimationFrame(update);
    }, { passive: true });

    function update() {
      raf = 0;
      cards.forEach((card) => {
        const r = card.getBoundingClientRect();
        const cx = r.left + r.width / 2;
        const cy = r.top + r.height / 2;
        const dx = mx - cx;
        const dy = my - cy;
        const dist = Math.hypot(dx, dy);

        // sheen position (only meaningful while pointer inside)
        const lx = ((mx - r.left) / r.width) * 100;
        const ly = ((my - r.top) / r.height) * 100;
        card.style.setProperty('--mx', `${lx}%`);
        card.style.setProperty('--my', `${ly}%`);

        // subtle proximity lift: max -3px when within 240px
        const range = 240;
        const lift = Math.max(0, 1 - dist / range) * -3;
        // only apply if not currently being directly hovered (CSS hover already lifts -6px)
        if (!card.matches(':hover')) {
          card.style.setProperty('--ty', `${lift}px`);
        } else {
          card.style.setProperty('--ty', `0px`);
        }
      });
    }
  }

  /* ── 3. Scroll reveal ───────────────────────────────────────────── */
  const reveals = root.querySelectorAll('.coze-reveal');
  if ('IntersectionObserver' in window && reveals.length) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -60px' });
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add('is-in'));
  }

  /* ── 4. Countdown ───────────────────────────────────────────────── */
  const countdownEls = root.querySelectorAll('[data-coze-countdown]');
  if (countdownEls.length) {
    // Reset at local midnight each day → "ends today" urgency
    const tick = () => {
      const now = new Date();
      const end = new Date(now);
      end.setHours(23, 59, 59, 999);
      const ms = end - now;
      const h = Math.floor(ms / 3.6e6);
      const m = Math.floor((ms % 3.6e6) / 6e4);
      const s = Math.floor((ms % 6e4) / 1000);
      const pad = (n) => String(n).padStart(2, '0');
      countdownEls.forEach((el) => {
        el.innerHTML =
          `<span>${pad(h)}</span>:<span>${pad(m)}</span>:<span>${pad(s)}</span>`;
      });
    };
    tick();
    setInterval(tick, 1000);
  }

  /* ── 5. Sticky buy bar ──────────────────────────────────────────── */
  const sticky = root.querySelector('[data-coze-sticky]');
  const heroCta = root.querySelector('[data-coze-hero-cta]');
  if (sticky && heroCta && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        sticky.classList.toggle('is-visible', !entry.isIntersecting);
      });
    }, { threshold: 0 });
    io.observe(heroCta);
  }
})();
