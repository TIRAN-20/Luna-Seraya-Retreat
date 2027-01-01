// Turns src/home/site.js into the HTML of the homepage and the head of the tour page. Runs while building (vite.config.js).
// This is a starting layout. Change the order, sizes and sections so that they suit the villa; keep the ids that home.js uses.
import { existsSync, readFileSync } from 'node:fs';
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
export function render(site, model, root) {
  const s = site, t = s.theme, V = model.villa;
  const file = `${root}/public/photos/sizes.json`, sizes = existsSync(file) ? JSON.parse(readFileSync(file)) : {};
  const img = (p, wide, first) => { const z = sizes[p.photo]; if (!z) console.warn(`  ! photo ${p.photo} is not in public/photos yet: node tools/photos.mjs`); return `<img ${first ? 'fetchpriority="high"' : 'loading="lazy"'} src="/photos/${p.photo}.webp"${z ? ` srcset="/photos/${p.photo}-s.webp ${z[2]}w, /photos/${p.photo}.webp ${z[0]}w" sizes="${wide}" width="${z[0]}" height="${z[1]}"` : ''} alt="${esc(p.alt)}">`; };
  const size = id => { const r = V.rooms.find(r => r.id === id); if (!r) return ''; const b = r.boxes.reduce((a, q) => [Math.min(a[0], q[0]), Math.max(a[1], q[1]), Math.min(a[2], q[2]), Math.max(a[3], q[3])], [1e9, -1e9, 1e9, -1e9]); return `${(b[1] - b[0]).toFixed(1)} × ${(b[3] - b[2]).toFixed(1)} m`; };
  const stop = r => V.spots.find(({ p }) => Math.abs(p[1] - r.y) < 1.2 && r.boxes.some(b => p[0] > b[0] && p[0] < b[1] && p[2] > b[2] && p[2] < b[3]));
  const links = [['villa', 'The house'], ['rooms', 'Rooms'], ['outside', 'Outside'], ['tour', '3D tour'], ['plan', 'Floor plan']], nav = links.map(([a, n]) => `<a href="#${a}">${n}</a>`).join('');
  const icon = `data:image/svg+xml,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='6' fill='${t.accent}'/><text x='16' y='23' text-anchor='middle' font-family='sans-serif' font-weight='600' font-size='20' fill='#fff'>${esc(s.name[0])}</text></svg>`)}`;
  const head = (title, tour) => `<title>${esc(title)}</title>
<meta name="description" content="${esc(s.description)}">
<meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(s.description)}"><meta property="og:type" content="website"><meta property="og:image" content="/photos/${tour ? s.tour.photo : s.hero.photo}.webp">
<meta name="theme-color" content="${tour ? t.night : t.page}">
<link rel="icon" href="${icon}">
<style>:root{--page:${t.page};--raised:${t.raised};--card:${t.card};--ink:${t.ink};--soft:${t.soft};--muted:${t.muted};--accent:${t.accent};--accent-deep:${t.accentDark};--night:${t.night};--line:${t.ink}24;--sans:${t.font};--r:${t.corner};--focus:${s.hero.focus};--focus-phone:${s.hero.focusPhone || s.hero.focus}}</style>`;
  // The house cut in half and seen from the veranda side, 100 units to the metre, with the sizes of villa/villa.py.
  const cut = () => {
    const X = v => Math.round(v * 100), Y = v => Math.round(-v * 100), pt = a => a.map(([x, y]) => `${X(x)},${Y(y)}`).join(' '), U = x => 6.2 - 1.2225 * Math.abs(x - 1.98), R = (c, x0, x1, y0, y1) => `<rect class="${c}" x="${X(x0)}" y="${Y(y1)}" width="${X(x1 - x0)}" height="${Math.round((y1 - y0) * 100)}"/>`, L = (c, ...p) => `<polyline class="${c}" points="${pt(p)}"/>`;
    const steps = Array.from({ length: 5 }, (_, i) => R('wood', 3.61 - .205 * i - .24, 3.63 - .205 * i, 1.79 + .2254 * i, 1.845 + .2254 * i)).join(''), part = (id, name, shape) => `<a href="./tour.html#${id}" data-part="${id}" aria-label="${name}, see it in 3D">${shape}</a>`;
    return `<svg class="cutSvg" viewBox="-470 -690 1200 850" role="group" aria-label="The house cut in half: bedroom below, loft above, bathroom at the side, pool outside">
  ${part('pool', 'Pool', `<polygon class="water" points="${pt([[-3.95, -.34], [-1.185, -.34], [-1.185, -1.45], [-3.95, -1.45]])}"/>`)}
  ${part('bath', 'Bathroom', `<rect class="air" x="460" y="-240" width="235" height="240"/>`)}
  ${part('bed1', 'Ground-floor bedroom', `<polygon class="air" points="${pt([[0, 0], [4.42, 0], [4.42, 2.62], [0, 2.62]])}"/>`)}
  ${part('loft', 'Loft bedroom', `<polygon class="air" points="${pt([[0, 2.747], [3.96, 2.747], [3.96, U(3.96)], [1.98, 6.2], [0, U(0)]])}"/>`)}
  <g class="solid">${R('mass', -.18, 0, -.16, 3.6)}${R('mass', 4.42, 4.6, -.16, 3)}${R('mass', 0, 2.81, 2.62, 2.747)}${R('mass', 6.95, 7.1, -.16, 2.6)}${R('mass', 4.6, 5.75, 2.4, 2.6)}<polygon class="roof" points="${pt([[-1.13, U(-1.13)], [1.98, 6.2], [5.09, U(5.09)], [5.09, U(5.09) + .2], [1.98, 6.42], [-1.13, U(-1.13) + .2]])}"/></g>
  ${L('line', [-4.7, -.2], [-4.25, -.2], [-4.25, -.18], [-3.95, -.18], [-3.95, -1.45], [-1.185, -1.45], [-1.185, -.18], [-.885, -.18], [-.885, -.16], [-.18, -.16])}${L('line', [-.18, -.02], [7.1, -.02])}${L('line', [7.1, -.16], [7.3, -.16])}
  ${steps}${L('steel', [3.66, 1.5], [2.81, 2.68])}${R('wood', 3.63, 4.42, 1.56, 1.62)}${L('steel', [2.81, 2.747], [2.81, 3.66], [0, 3.66])}${Array.from({ length: 24 }, (_, i) => L('rod', [.1 + i * .116, 2.747], [.1 + i * .116, 3.66])).join('')}
  ${R('wood', .575, 2.6, .143, .358)}${R('cloth', .67, 2.5, .358, .58)}${R('wood', .19, 2.97, .58, 1.3)}${R('wood', 0, 2.03, 2.79, 2.97)}${R('cloth', 0, 2, 2.97, 3.2)}${R('cloth', .03, .3, 3.2, 3.5)}
  <g class="dims">${L('dim', [-1.5, -.02], [-1.5, 6.42])}${L('dim', [-1.58, -.02], [-1.42, -.02])}${L('dim', [-1.58, 6.42], [-1.42, 6.42])}<text x="-165" y="-420" text-anchor="end">6.4 m</text>${L('dim', [0, .5 - 1.2], [4.42, .5 - 1.2])}${L('dim', [0, -.62], [0, -.78])}${L('dim', [4.42, -.62], [4.42, -.78])}<text x="221" y="118" text-anchor="middle">4.4 m</text></g></svg>`;
  };
  const body = `<a class="skip" href="#villa">Skip to content</a>
<header class="nav" id="nav"><div class="wrap">
  <a class="brand" href="#top" aria-label="${esc(s.full)}">${esc(s.name)}<span class="long">${esc(s.full.slice(s.name.length))}</span></a>
  <nav id="links" aria-label="Main">${nav}</nav>
  <a class="btn small" href="#stay">Check dates</a>
  <button class="menu" id="menu" aria-expanded="false" aria-controls="links">Menu</button>
</div></header>
<main id="top">
<section class="hero">${img(s.hero, '100vw', true)}
  <div class="wrap"><h1>${esc(s.hero.head)}</h1>
    <div class="heroSide"><p>${esc(s.hero.text)}</p><div class="actions"><a class="btn light" href="#stay">Check dates</a><a class="btn ghost" href="#tour">Walk through in 3D</a></div></div></div>
</section>
<section class="sec" id="villa"><div class="wrap">
  <div class="head"><h2>${esc(s.section.head)}</h2><p class="lead">${esc(s.section.text)}</p></div>
  <div class="cut">${cut()}
    <div class="cutSide"><ul class="cutList">${s.section.parts.map(p => `<li><a href="./tour.html#${p.at}" data-part="${p.at}"><strong>${esc(p.name)}</strong><span>${esc(p.text)}</span></a></li>`).join('')}</ul>
    <dl class="spec">${s.facts.map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}</dl></div></div>
</div></section>
<section class="sec" id="rooms"><div class="wrap">
  <div class="head"><h2>The rooms</h2><p class="lead">${esc(s.roomsText)}</p></div>
  <div class="rooms">${s.rooms.map(r => `<a class="room w${r.width || 6}" href="./tour.html#${r.at}"><span class="ph">${img(r, '(max-width:760px) 100vw, 60vw')}</span><h3>${esc(r.name)}${size(r.room) ? ` <span class="sz">${size(r.room)}</span>` : ''}</h3><p>${esc(r.text)}</p><span class="go">See it in 3D</span></a>`).join('')}</div>
</div></section>
<section class="sec" id="outside"><div class="wrap">
  <div class="head"><h2>${esc(s.outside.head)}</h2><p class="lead">${esc(s.outside.text)}</p></div>
  <div class="pair">${s.outside.photos.map(p => `<figure class="w${p.width}">${img(p, '(max-width:760px) 100vw, 60vw')}<figcaption>${esc(p.caption)}</figcaption></figure>`).join('')}</div>
  <div class="meal">${img(s.restaurant, '(max-width:760px) 100vw, 66vw')}<div><h3>${esc(s.restaurant.head)}</h3><p>${esc(s.restaurant.text)}</p><a class="go" href="./tour.html#${s.restaurant.at}">See it in 3D</a></div></div>
</div></section>
<section class="sec tour" id="tour">
  <div class="wrap head"><h2>Walk through it before you book</h2><p class="lead">Drag to look around, tap the floor to walk there, or pick a room.</p></div>
  <div class="tourBox" id="tourBox">${img(s.tour, '100vw')}<a class="btn light tourStart" id="tourStart" href="./tour.html">Start the 3D tour</a></div>
  <p class="wrap fine tourNote"><span>The tour is a 3D model made from the photos.${model.size ? ` It loads about ${model.size.big} MB the first time, or ${model.size.phone} MB on a phone.` : ''}</span><span class="tourLinks"><button type="button" id="tourClose" hidden>Close the tour</button><a href="./tour.html">Open it on a full page</a></span></p>
</section>
<section class="sec" id="plan"><div class="wrap">
  <div class="head"><h2>Floor plan</h2><p class="lead">Pick a room on the plan or in the list to stand in it in 3D.</p></div>
  <div class="planGrid"><div class="planBox"><div class="levels" id="levels" hidden></div><svg id="planSvg" class="plan"></svg></div>
  <ul class="planList">${V.rooms.map(r => { const at = stop(r); return at ? `<li><a href="./tour.html#${at.id}"><strong>${esc(r.name)}</strong><span class="num">${size(r.id)}</span></a></li>` : ''; }).join('')}</ul></div>
  <p class="fine">Measured from photos, so all sizes on this page are approximate.</p>
</div></section>
<section class="sec" id="stay"><div class="wrap stay"><div class="stayMain">
    <h2>Book on Airbnb</h2><p class="lead">Put in your dates and the listing opens with them filled in. Airbnb shows the price and whether the nights are free.</p>
    <form class="form" id="form">
      <label class="field wide"><span>Arrival</span><input type="date" name="date" id="date" required></label>
      ${[['nights', 'Nights', 2], ['guests', 'Guests', Math.min(2, s.maxGuests)]].map(([id, n, v]) => `<div class="field"><span id="${id}L">${n}</span><div class="step"><button type="button" data-step="${id}" data-d="-1" aria-label="Fewer ${id}">−</button><output id="${id}" aria-labelledby="${id}L">${v}</output><button type="button" data-step="${id}" data-d="1" aria-label="More ${id}">+</button></div></div>`).join('')}
      <button class="btn wide" type="submit">See price on Airbnb</button><p class="fine wide" id="formNote">Opens airbnb.com in a new tab. <a href="${esc(s.contact.airbnb)}" target="_blank" rel="noopener">Open the listing without dates</a></p>
    </form></div>${img(s.photo, '(max-width:760px) 100vw, 40vw')}</div></section>
</main>
<footer class="footer"><div class="wrap"><div class="footGrid"><div><a class="brand" href="#top">${esc(s.full)}</a><p>${esc(s.place)}</p></div><nav aria-label="Look around">${nav}</nav><nav aria-label="Contact" id="contact"></nav></div></div></footer>`;
  return { home: { head: head(s.title), body }, tour: { head: head(`${s.full}: 3D tour`, true) }, name: esc(s.full) };
}
