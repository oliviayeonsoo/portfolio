/* 3단 접지 팜플렛: 접힘 -> 겉면 -> 안면. PC는 세 칸을 나란히, 모바일은 한 칸씩 */
document.querySelectorAll('.pam').forEach(box => {
  const $ = s => box.querySelector(s), $$ = s => [...box.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion:reduce)'), small = matchMedia('(max-width:999px)');
  const view = $('.view'), one = $('.one'), faces = [...one.children], bar = $('p'), go = $('.go'), shut = $('.shut'), pv = $('.pv'), nx = $('.nx'), no = $('.no'), say = $('.sr');
  const outer = $$('.sheet .out').sort((a, b) => a.dataset.n - b.dataset.n), inner = $$('.sheet .in').sort((a, b) => a.dataset.n - b.dataset.n);
  let side = '', k = 2, turn = 0, touched = false;           // side: '' 접힘, 'out' 겉면, 'in' 안면
  const pic = () => (side === 'in' ? inner : outer)[side ? k : 2];
  const put = (el, src) => { el.src = src.src; el.alt = src.alt; };
  function draw(dir) {
    view.classList.toggle('open', !!side); view.classList.toggle('flip', side === 'in'); bar.classList.toggle('is-open', !!side);
    outer.forEach((m, i) => m.setAttribute('aria-hidden', side === 'in' || (!side && i !== 2)));
    inner.forEach(m => m.setAttribute('aria-hidden', side !== 'in'));
    if (dir) turn += dir;
    const up = Math.abs(turn) % 2; put(faces[up], pic());
    faces.forEach((m, i) => m.setAttribute('aria-hidden', i !== up));
    one.style.transform = `rotateY(${turn * 180}deg)`;
    go.textContent = side ? '뒤집기' : '펼치기'; shut.hidden = !side;
    no.textContent = `${side === 'in' ? '안면' : '겉면'} ${k + 1} / 3`;
    pv.disabled = side === 'out' && k === 0; nx.disabled = side === 'in' && k === 2;
    say.textContent = !touched ? '' : small.matches ? pic().alt : side ? `팜플렛 ${side === 'in' ? '안면' : '겉면'} 세 칸` : '팜플렛 접힘';
  }
  const open = () => { side = 'out'; k = 0; draw(-1); };
  const flip = () => { side = side === 'in' ? 'out' : 'in'; k = 0; draw(-1); };
  const step = d => {
    if (k + d >= 0 && k + d < 3) k += d;
    else if (d > 0 && side === 'out') { side = 'in'; k = 0; }
    else if (d < 0 && side === 'in') { side = 'out'; k = 2; }
    else return;
    draw(-d);
  };
  const act = f => () => { touched = true; f(); };
  go.addEventListener('click', act(() => side ? flip() : open()));
  shut.addEventListener('click', act(() => { side = ''; k = 2; draw(1); go.focus({ preventScroll: true }); }));
  pv.addEventListener('click', act(() => step(-1))); nx.addEventListener('click', act(() => step(1)));
  let x0 = null, slid = false;
  view.addEventListener('touchstart', e => { slid = false; x0 = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  view.addEventListener('touchend', e => { if (x0 === null || !small.matches || !side) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) { slid = true; act(() => step(dx < 0 ? 1 : -1))(); } });
  view.addEventListener('click', act(() => { if (slid) { slid = false; return; } if (!side) open(); else if (small.matches) step(1); else flip(); }));
  small.addEventListener('change', () => draw());
  if (calm.matches) { side = 'out'; k = 0; }
  draw();
  if (calm.matches) return;
  const io = new IntersectionObserver(([e]) => { if (!e.isIntersecting) return; io.disconnect(); setTimeout(() => { if (!side && !touched) open(); }, 350); }, { threshold: .6 });
  io.observe(view);
});
