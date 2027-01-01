import { drawPlan } from '../plan.js';
import SITE from './site.js';

const CONTACT = SITE.contact, NAME = SITE.name;

const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

// ---------- nav ----------
const nav = $('#nav'), links = $('#links'), menu = $('#menu');
const setMenu = v => { links.classList.toggle('open', v); menu.setAttribute('aria-expanded', v); };
menu.onclick = () => setMenu(!links.classList.contains('open'));
links.onclick = () => setMenu(false);
addEventListener('keydown', e => { if (e.key === 'Escape' && links.classList.contains('open')) { setMenu(false); menu.focus(); } });
document.addEventListener('click', e => { if (!nav.contains(e.target)) setMenu(false); });

// ---------- floor plan, drawn from the same numbers as the 3D model ----------
const plan = drawPlan($('#planSvg'), id => { openTour(id); tourBox.scrollIntoView({ block: 'center', behavior: calm.matches ? 'auto' : 'smooth' }); });
if (plan.levels.length > 1) { const box = $('#levels'), show = l => { plan.level(l); [...box.children].forEach((b, i) => b.setAttribute('aria-pressed', plan.levels[i] === l)); }; box.hidden = false; box.innerHTML = plan.levels.map((l, i) => `<button type="button">${i ? (plan.levels.length > 2 ? `Upper floor ${i}` : 'Upstairs') : 'Downstairs'}</button>`).join(''); [...box.children].forEach((b, i) => { b.onclick = () => show(plan.levels[i]); }); show(plan.levels[0]); }

// ---------- 3D tour, loaded into the page only when asked for ----------
const tourBox = $('#tourBox'), tourCover = [...tourBox.children], tourClose = $('#tourClose'); let tourFrame = null;
function openTour(room) {
  const url = new URL(`tour.html${room ? `#${room}` : ''}`, document.baseURI).href;
  if (!tourFrame) {
    tourFrame = document.createElement('iframe'); tourFrame.name = 'villa-embed'; tourFrame.title = `3D tour of ${NAME}`; tourFrame.src = url;
    tourBox.replaceChildren(tourFrame); tourClose.hidden = false;
  } else if (room) tourFrame.contentWindow.location.replace(url);
  tourFrame.focus({ preventScroll: true });
}
tourClose.addEventListener('click', () => { tourFrame = null; tourBox.replaceChildren(...tourCover); tourClose.hidden = true; $('#tourStart').focus({ preventScroll: true }); });
document.addEventListener('click', e => {
  const a = e.target.closest('a[href*="tour.html"]'); if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.closest('.tourNote')) return;
  e.preventDefault(); openTour(a.hash.slice(1)); tourBox.scrollIntoView({ block: 'center', behavior: calm.matches ? 'auto' : 'smooth' });
});

// ---------- the drawing of the house: pointing at a name lights the room, and the other way round ----------
const parts = $$('[data-part]');
for (const e of parts) for (const [on, off] of [['pointerenter', 'pointerleave'], ['focus', 'blur']]) { const set = v => () => parts.forEach(p => p.classList.toggle('lit', v && p.dataset.part === e.dataset.part)); e.addEventListener(on, set(true)); e.addEventListener(off, set(false)); }

// ---------- dates: the listing opens with them filled in ----------
const date = $('#date'), n = { nights: 2, guests: 2 }, lim = { nights: [1, 30], guests: [1, SITE.maxGuests] };
{ const d = new Date(); date.min = new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10); }
const step = (k, d) => { n[k] = clamp(n[k] + d, ...lim[k]); $(`#${k}`).textContent = n[k]; $$(`[data-step=${k}]`).forEach(b => b.disabled = n[k] === lim[k][b.dataset.d > 0 ? 1 : 0]); };
$$('[data-step]').forEach(b => b.onclick = () => step(b.dataset.step, +b.dataset.d)); step('nights', 0); step('guests', 0);
$('#form').onsubmit = e => {
  e.preventDefault();
  const out = new Date(`${date.value}T12:00Z`); out.setUTCDate(out.getUTCDate() + n.nights);
  open(`${CONTACT.airbnb}?${new URLSearchParams({ check_in: date.value, check_out: out.toISOString().slice(0, 10), adults: n.guests })}`, '_blank', 'noopener');
};
const contact = [['WhatsApp', CONTACT.whatsapp && `https://wa.me/${CONTACT.whatsapp}`], ['Email', CONTACT.email && `mailto:${CONTACT.email}`], ['Airbnb', CONTACT.airbnb]].filter(c => c[1]);
if (contact.length) for (const [t, h] of contact) { const a = document.createElement('a'); a.href = h; a.textContent = t; $('#contact').append(a); } else $('#contact').remove();
