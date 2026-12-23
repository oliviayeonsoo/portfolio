(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], B = document.body;
const pc = matchMedia('(min-width:1000px)'), calm = matchMedia('(prefers-reduced-motion:reduce)'), fine = matchMedia('(hover:hover) and (pointer:fine)');

/* 모바일 목록 */
const ham = $('.ham'), side = $('.side'), main = $('main');
const menu = on => { document.documentElement.classList.toggle('menu', on); if (ham) { ham.setAttribute('aria-expanded', on); ham.setAttribute('aria-label', on ? '목록 닫기' : '목록 열기'); } main.inert = on; };
ham?.addEventListener('click', () => menu(!document.documentElement.classList.contains('menu')));
pc.addEventListener('change', () => menu(false));
addEventListener('pageshow', () => menu(false));

/* 접고 펴기 */
const fold = (box, on) => { box.classList.toggle('open', on); $('button', box).setAttribute('aria-expanded', on); };

/* 일정 */
const cal = $('.cal'), cb = $('.calb');
if (cal) {
  const now = new Date(), base = new Date(now.getFullYear(), now.getMonth(), 1); let off = 0;
  const draw = () => {
    const m = new Date(base.getFullYear(), base.getMonth() + off, 1), n = new Date(m.getFullYear(), m.getMonth() + 1, 0).getDate(), t = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    let h = `<div><div class="mon"><button aria-label="이전 달" ${off ? '' : 'disabled'}>‹</button><span aria-live="polite">${m.getFullYear() === now.getFullYear() ? '' : m.getFullYear() + '년 '}${m.getMonth() + 1}월</span><button aria-label="다음 달">›</button></div><div class="wk d" aria-hidden="true">${[...'일월화수목금토'].map(d => `<span>${d}</span>`).join('')}</div>`;
    for (let i = 1 - m.getDay(); i <= n; i += 7) {
      h += '<div class="wk">';
      for (let j = i; j < i + 7; j++) {
        if (j < 1 || j > n) { h += '<span></span>'; continue; }
        const d = new Date(m.getFullYear(), m.getMonth(), j);
        h += d < t ? `<span class="old">${j}</span>` : `<a href="${cb.dataset.href}" target="_blank" rel="noopener" aria-label="${m.getMonth() + 1}월 ${j}일, 예약 페이지 열기"${+d === +t ? ' class="now"' : ''}>${j}</a>`;
      }
      h += '</div>';
    }
    cb.innerHTML = h + '</div>';
    const [a, b] = $$('.mon button', cb); a.onclick = () => { off--; draw(); }; b.onclick = () => { off++; draw(); };
  };
  draw();
  $('.calh').addEventListener('click', () => fold(cal, !cal.classList.contains('open')));
}

/* 뒤로가기: 홈에서 왔으면 보던 자리로 */
$$('[data-back]').forEach(a => a.addEventListener('click', e => {
  let r; try { r = new URL(document.referrer); } catch { return; }
  if (r.origin === location.origin && r.pathname.replace(/index\.html$/, '') === new URL(a.href).pathname && history.length > 1) { e.preventDefault(); history.back(); }
}));

/* 슬라이드 */
$$('.deck').forEach(dk => {
  const ul = $('ul', dk), li = $$('li', ul), num = $('p b', dk), pv = $('.pv', dk), nx = $('.nx', dk);
  const step = () => li.length > 1 ? li[1].offsetLeft - li[0].offsetLeft : 1;
  const end = () => ul.scrollLeft >= ul.scrollWidth - ul.clientWidth - 2;
  const at = () => end() && ul.scrollLeft > 2 ? li.length - 1 : Math.round(ul.scrollLeft / step());
  const upd = () => { num.textContent = at() + 1; if (pv) { pv.disabled = ul.scrollLeft < 2; nx.disabled = end(); } };
  const move = d => ul.scrollTo({ left: (Math.round(ul.scrollLeft / step()) + d) * step(), behavior: calm.matches ? 'auto' : 'smooth' });
  if (pv) { pv.onclick = () => move(-1); nx.onclick = () => move(1); ul.addEventListener('scroll', upd, { passive: true }); }
  li.forEach((l, i) => $('button', l).addEventListener('click', () => big(li, i)));
});
function big(li, i) {
  const d = document.createElement('dialog'); d.setAttribute('aria-label', '슬라이드 크게 보기');
  d.innerHTML = `<div class="lb"><img alt=""><p>${li.length > 1 ? '<button class="pv" aria-label="이전 슬라이드"><i></i></button>' : ''}<span></span>${li.length > 1 ? '<button class="nx" aria-label="다음 슬라이드"><i></i></button>' : ''}</p><button class="x" aria-label="닫기"></button></div>`;
  const im = $('img', d), go = k => { if (k < 0 || k >= li.length) return; i = k; const s = $('img', li[i]); im.src = s.src; im.alt = s.alt; $('span', d).textContent = `${i + 1} / ${li.length}`; if (li.length > 1) { $('.pv', d).disabled = !i; $('.nx', d).disabled = i === li.length - 1; } };
  B.append(d); d.showModal(); go(i); B.style.overflow = 'hidden';
  d.addEventListener('click', e => { if (e.target.closest('.pv')) go(i - 1); else if (e.target.closest('.nx')) go(i + 1); else if (e.target !== im) d.close(); });
  d.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(i - 1); if (e.key === 'ArrowRight') go(i + 1); });
  let x0 = null; im.addEventListener('touchstart', e => { x0 = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  im.addEventListener('touchend', e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) go(i + (dx < 0 ? 1 : -1)); });
  d.addEventListener('close', () => { B.style.overflow = ''; d.remove(); const u = li[0].parentNode; u.scrollLeft = li[i].offsetLeft - li[0].offsetLeft; $('button', li[i]).focus({ preventScroll: true }); });
}
if (!B.classList.contains('home')) return;

/* 책장 */
const st = $('.stage'), bks = $$('.bk'), cvs = $$('.cv'), infs = $$('.inf'), prof = $('.prof'), cover = $('.cover'), por = $('.por');
let cur = -1;
const open = i => { cur = i; [bks, cvs, infs].forEach(l => l.forEach(b => b.classList.toggle('on', +b.dataset.i === i))); st.classList.toggle('open-book', i >= 0); };
const mode = m => { st.classList.toggle('time', m === 'time'); $$('.tog button').forEach(b => b.setAttribute('aria-pressed', b.dataset.m === m)); };
const profile = on => { st.classList.toggle('open-prof', on); prof.inert = !on; if (on) { open(-1); $('.x', prof).focus({ preventScroll: true }); } else { por.setAttribute('aria-pressed', false); $('span', por).textContent = '눌러서 실제 모습 보기'; cover.focus({ preventScroll: true }); } };
bks.forEach(b => b.addEventListener('click', e => { e.stopPropagation(); const i = +b.dataset.i; if (cur === i) return open(-1); mode('shelf'); open(i); }));
$$('.tog button').forEach(b => b.addEventListener('click', () => { if (st.classList.contains('open-prof')) profile(false); open(-1); mode(b.dataset.m); }));
$$('[data-close]').forEach(b => b.addEventListener('click', () => { const k = cur; open(-1); bks[k]?.focus({ preventScroll: true }); }));
cover.addEventListener('click', e => { e.stopPropagation(); profile(true); });
$('.x', prof).addEventListener('click', () => profile(false));
por.addEventListener('click', () => { const on = por.getAttribute('aria-pressed') !== 'true'; por.setAttribute('aria-pressed', on); $('span', por).textContent = on ? '눌러서 그림 보기' : '눌러서 실제 모습 보기'; });
st.addEventListener('click', e => { if (e.target.closest('.prof,.inf div,.tog,.cv')) return; if (st.classList.contains('open-prof')) profile(false); else if (cur >= 0) open(-1); });
addEventListener('keydown', e => { if (e.key !== 'Escape') return; if (document.documentElement.classList.contains('menu')) return menu(false); if (st.classList.contains('open-prof')) profile(false); else open(-1); });
const secs = $$('.acc section');
secs.forEach(s => $('button', s).addEventListener('click', () => { const on = !s.classList.contains('open'); secs.forEach(o => fold(o, o === s && on)); }));
fold(secs[0], true);

/* 커튼 */
const cu = $$('.cur li'); const cur1 = l => cu.forEach(x => x.classList.toggle('on', x === l));
cu.forEach(l => {
  l.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse' && pc.matches) cur1(l); });
  const a = $('a', l); a.addEventListener('focus', () => { if (a.matches(':focus-visible')) cur1(l); });
  a.addEventListener('click', e => { if (!l.classList.contains('on')) { e.preventDefault(); cur1(l); } });
});
/* 첫마디 */
const ev = $$('.ev li'), ph = $$('.ph'); const say = i => { ev.forEach((x, k) => x.classList.toggle('on', k === i)); ph.forEach((x, k) => { x.classList.toggle('on', k === i); x.setAttribute('aria-hidden', k !== i); }); };
say(0);
ev.forEach((l, i) => {
  l.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') say(i); });
  const a = $('a', l); a.addEventListener('focus', () => { if (a.matches(':focus-visible')) say(i); });
  a.addEventListener('click', e => { if (!l.classList.contains('on')) { e.preventDefault(); say(i); } });
});
$('.phs').addEventListener('click', () => $('.ev .on a').click());
$('.phs').style.cursor = 'pointer';
/* 연구 */
$$('.re li').forEach(l => $('button', l).addEventListener('click', () => fold(l, !l.classList.contains('open'))));

/* 스크롤 한 번에 한 칸 (PC, 마우스와 트랙패드) */
const pages = [$('.hero'), ...$$('.sec')], root = document.scrollingElement;
let raf = 0, until = 0, last = 0, ld = 0, target = 0;
const topOf = i => pages[i].offsetTop, near = () => pages.reduce((b, p, i) => Math.abs(topOf(i) - scrollY) < Math.abs(topOf(b) - scrollY) ? i : b, 0);
const ease = x => x < .5 ? 8 * x ** 4 : 1 - (-2 * x + 2) ** 4 / 2;
function go(i, foc) {
  i = Math.max(0, Math.min(pages.length - 1, i)); target = i;
  const a = scrollY, b = topOf(i) - (pc.matches ? 0 : $('.bar').offsetHeight), t0 = performance.now(), T = calm.matches ? 0 : 950;
  cancelAnimationFrame(raf); if (Math.abs(a - b) < 2) return; until = t0 + T;
  const f = t => { const k = T ? Math.min(1, Math.max(0, (t - t0) / T)) : 1; scrollTo(0, a + (b - a) * ease(k)); if (k < 1) raf = requestAnimationFrame(f); };
  raf = requestAnimationFrame(f);
}
const one = () => pc.matches && fine.matches && innerHeight >= 600;
const canScroll = (el, dy) => { for (; el && el !== B; el = el.parentElement) { if (el.scrollHeight > el.clientHeight + 2 && /auto|scroll/.test(getComputedStyle(el).overflowY) && (dy > 0 ? el.scrollTop + el.clientHeight < el.scrollHeight - 1 : el.scrollTop > 0)) return true; } return false; };
addEventListener('wheel', e => {
  if (e.ctrlKey || !one() || Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
  if (canScroll(e.target, e.deltaY)) return;
  e.preventDefault();
  const t = performance.now(), d = Math.abs(e.deltaY) * (e.deltaMode ? 30 : 1), fresh = t - last > 140 || (d > ld * 1.7 && d > 14) || t > until + 420;
  last = t; ld = d; if (t < until + 60 || !fresh || d < 4) return;
  go(near() + Math.sign(e.deltaY));
}, { passive: false });
addEventListener('keydown', e => {
  if (!one() || e.altKey || e.ctrlKey || e.metaKey || /INPUT|TEXTAREA/.test(e.target.tagName)) return;
  if (e.key === ' ' && e.target.closest('button,a')) return;
  const s = { ArrowDown: 1, PageDown: 1, ' ': e.shiftKey ? -1 : 1, ArrowUp: -1, PageUp: -1 }[e.key];
  if (s) { e.preventDefault(); if (performance.now() > until) go(near() + s); } else if (e.key === 'Home') { e.preventDefault(); go(0); } else if (e.key === 'End') { e.preventDefault(); go(9); }
});
$$('[data-sec]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); menu(false); go(pages.findIndex(p => p.id === a.dataset.sec)); }));
$$('.home .me').forEach(a => a.addEventListener('click', e => { e.preventDefault(); menu(false); go(0); }));
let sc; addEventListener('scroll', () => { clearTimeout(sc); if (one()) sc = setTimeout(() => { if (performance.now() > until + 100 && Math.abs(topOf(near()) - scrollY) > 2) go(near()); }, 260); }, { passive: true });
let rz; addEventListener('resize', () => { clearTimeout(rz); const i = near(); rz = setTimeout(() => { if (one()) scrollTo(0, topOf(i)); }, 160); });
})();
