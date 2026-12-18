// Runner game for the GitHub profile: a cartoon Van runs under the contribution grid,
// jumps up under every busy week, and the green squares in that week pop out as coins.
// An original game, drawn in plain SVG with CSS animation,
// so it moves inside a README <img> the same way the snake does.
//
// Usage:
//   node runner.mjs <contrib.json> <out dir>          // contrib.json = GitHub GraphQL contributionCalendar answer
//   GITHUB_TOKEN=... node runner.mjs --fetch <user> <out dir>
// Writes runner.svg (GitHub light) and runner-dark.svg (GitHub dark).
import fs from 'fs';
import path from 'path';

const QUERY = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount contributionLevel weekday}}}}}}';

async function load(argv) {
  if (argv[0] === '--fetch') {
    const r = await fetch('https://api.github.com/graphql', {
      method: 'POST',
      headers: { Authorization: `bearer ${process.env.GITHUB_TOKEN}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: QUERY, variables: { u: argv[1] } }),
    });
    if (!r.ok) throw new Error(`GitHub answered ${r.status}`);
    return { cal: (await r.json()).data.user.contributionsCollection.contributionCalendar, out: argv[2] };
  }
  return { cal: JSON.parse(fs.readFileSync(argv[0], 'utf8')).data.user.contributionsCollection.contributionCalendar, out: argv[1] };
}

const LEVEL = { NONE: 0, FIRST_QUARTILE: 1, SECOND_QUARTILE: 2, THIRD_QUARTILE: 3, FOURTH_QUARTILE: 4 };
const THEMES = {
  light: { cells: ['#ebedf0', '#9be9a8', '#40c463', '#30a14e', '#216e39'], ground: '#d0d7de', text: '#59636e', edge: 'none' },
  dark: { cells: ['#161b22', '#0e4429', '#006d32', '#26a641', '#39d353'], ground: '#30363d', text: '#9198a1', edge: 'rgba(255,255,255,.45)' },
};
const GOLD = '#F5C542', CELL = 12, STEP = 16, LOOP = 24; // seconds per run
const f = (n) => +n.toFixed(2);

// Cartoon Van in a flat cartoon style
// : no outlines, flat colour plus one darker shade, big head, round body, noodle arms and legs,
// mitten hands. His look: aviator sunglasses, short black hair, full beard, black tee,
// grey jeans, brown shoes. Origin at the feet, 100 units tall, facing right.
export function cartoonVan(mode) {
  const C = { skin: '#C68A63', skinS: '#A86F4C', hair: '#1C1A19', beard: '#2B2522', beardS: '#1E1A18',
    tee: mode === 'dark' ? '#2C2C2E' : '#1D1D1F', teeS: mode === 'dark' ? '#202022' : '#0F0F10',
    jean: '#7C8594', jeanS: '#5F6773', shoe: '#8B5A2B', shoeS: '#6B4220', lens: '#121212', glint: '#FFFFFF',
    mouth: '#5A1E1E', tongue: '#E8736B', teeth: '#FFFFFF', cheek: '#E39A78' };
  const leg = (cls, col, colS, dx = 0) => `<g class="leg ${cls}" transform="translate(${dx} 0)">
      <path d="M0 -34 Q1 -18 1 -6" stroke="${col}" stroke-width="9" stroke-linecap="round" fill="none"/>
      <path d="M-3 -6 h12 q4 0 4 4 v2 h-18 v-2 q0 -4 2 -4z" fill="${C.shoe}"/><rect x="-4" y="-1.5" width="18" height="2.5" rx="1.2" fill="${C.shoeS}"/></g>`;
  const arm = (cls, col, dx = 0) => `<g class="arm ${cls}" transform="translate(${dx} 0)">
      <circle cx="0" cy="-60" r="6" fill="${C.tee}"/>
      <path d="M0 -58 Q-1 -50 3 -45" stroke="${col}" stroke-width="6" stroke-linecap="round" fill="none"/>
      <circle cx="4" cy="-43" r="4.4" fill="${col}"/></g>`;
  return `<g class="me">
    ${leg('back', C.jeanS, C.jeanS, -4)}
    ${arm('back', C.skinS, -9)}
    <path d="M-15 -58 q0 -10 15 -10 q15 0 15 10 v20 q0 6 -15 6 q-15 0 -15 -6z" fill="${C.tee}"/>
    <path d="M-15 -44 v6 q0 6 15 6 q15 0 15 -6 v-6 q0 6 -15 6 q-15 0 -15 -6z" fill="${C.teeS}"/>
    <path d="M-6 -68 q6 5 12 0" stroke="${C.skinS}" stroke-width="2.4" fill="none" stroke-linecap="round"/>
    <rect x="-13" y="-36" width="26" height="6" rx="3" fill="${C.jean}"/>
    ${leg('front', C.jean, C.jeanS, 3)}
    <circle cx="2" cy="-84" r="17" fill="${C.skin}"/>
    <ellipse cx="-13" cy="-83" rx="4" ry="5" fill="${C.skinS}"/>
    <path d="M-16 -86 q-3 -20 17 -20 q18 0 19 14 q-6 -6 -17 -5 q-11 1 -14 11z" fill="${C.hair}"/><path d="M-14 -96 q8 -9 22 -6" stroke="#3A3532" stroke-width="2" fill="none" stroke-linecap="round"/>
    <path d="M-12 -82 q0 16 14 17 q14 -1 16 -16 q-3 4 -7 4 q-2 -4 -9 -4 q-7 0 -9 4 q-3 0 -5 -5z" fill="${C.beard}"/>
    <path d="M-6 -71 q8 7 18 -1 q-4 6 -9 6 q-6 0 -9 -5z" fill="${C.beardS}"/>
    <path d="M4 -76 q5 6 10 0 q-1 5 -5 5 q-4 0 -5 -5z" fill="${C.mouth}"/><path d="M5.5 -75.6 h7" stroke="${C.teeth}" stroke-width="1.6"/>
    <ellipse cx="9" cy="-72.6" rx="2.6" ry="1.4" fill="${C.tongue}"/>
    <path d="M-6 -88 h26" stroke="${C.lens}" stroke-width="2"/>
    <path d="M-3 -88 h9 q1 7 -4.5 7.5 q-5 0 -4.5 -7.5z" fill="${C.lens}"/>
    <path d="M10 -88 h9 q0 7 -4.5 7.5 q-5 0 -4.5 -7.5z" fill="${C.lens}"/>
    <path d="M-1 -86.6 l3 0 M12 -86.6 l3 0" stroke="${C.glint}" stroke-width="1.3" stroke-linecap="round" opacity=".85"/>
    ${arm('front', C.skin, 4)}
  </g>`;
}

// Optional 3D character: a walk clip rendered to frames
// and played as a flip book so it still moves inside a README <img>.
// FRAMES env = a folder of f00.webp, f01.webp ... Each frame is 120 by 160, feet at the bottom.
const FRAMES = process.env.FRAMES ? fs.readdirSync(process.env.FRAMES).filter((n) => /\.(webp|png)$/.test(n)).sort()
  .map((n) => `data:image/${n.endsWith('webp') ? 'webp' : 'png'};base64,` + fs.readFileSync(path.join(process.env.FRAMES, n)).toString('base64')) : null;
const CYCLE = 1.6; // seconds for the whole walk clip, sped up so he runs
// A flat cartoon person, the boy in the blue cap:
// PERSON env = a file with his SVG. He faces us, so he runs with a waddle:
// a quick bob and a side to side tilt.
const PERSON = process.env.PERSON ? fs.readFileSync(process.env.PERSON, 'utf8') : null;
function waddle() {
  if (PERSON.includes('class="lg')) return { css: '', me: `<g transform="scale(.29)">${PERSON}</g>` }; // walks on its own
  return { css: `.kid{transform-box:fill-box;transform-origin:50% 100%;animation:waddle .36s ease-in-out infinite alternate}@keyframes waddle{from{transform:translateY(0) rotate(-6deg)}to{transform:translateY(-4px) rotate(6deg)}}`,
    me: `<g class="kid"><g transform="scale(.29)">${PERSON}</g></g>` };
}

function flipBook() {
  const n = FRAMES.length, slot = f(100 / n);
  return { css: `.fr{opacity:0;animation:fr ${CYCLE}s step-end infinite}@keyframes fr{0%{opacity:1}${slot}%,100%{opacity:0}}`,
    me: FRAMES.map((src, i) => `<image class="fr" href="${src}" x="-24" y="-64" width="48" height="64" style="animation-delay:${f(-CYCLE * (n - i) / n)}s"/>`).join('') };
}

function svg(cal, mode) {
  const t = THEMES[mode], weeks = cal.weeks, W = weeks.length * STEP;
  const reaches = !!PERSON && PERSON.includes('class="up"'); // the boy punches up with his hand
  const gridH = 7 * STEP, groundY = gridH + (reaches ? 98 : 76); // at the top of a hop the hand (or the hair) touches the grid
  const runEnd = 90; // percent of the loop when he leaves on the right
  const at = (x) => f(((x + 30) / (W + 60)) * runEnd); // percent when his middle is at x
  let css = '', cells = '', coins = '', jumps = [];
  weeks.forEach((w, i) => {
    const x = i * STEP, busy = w.contributionDays.some((d) => d.contributionCount > 0), p = at(x + CELL / 2);
    if (busy) {
      jumps.push(p);
      css += `@keyframes w${i}{0%,${f(p - 0.2)}%{fill:var(--l)}${f(p + 0.1)}%{fill:${GOLD}}${f(p + 1.2)}%,96%{fill:${t.cells[0]}}100%{fill:var(--l)}}`;
      css += `@keyframes k${i}{0%,${f(p - 0.1)}%{opacity:0;transform:translateY(0)}${f(p + 0.2)}%{opacity:1}${f(p + 2.4)}%,100%{opacity:0;transform:translateY(-34px)}}`;
      coins += `<g class="coin" style="animation-name:k${i}"><circle cx="${x + CELL / 2}" cy="-4" r="5" fill="${GOLD}" stroke="#B8860B" stroke-width="1"/><rect x="${x + CELL / 2 - 1}" y="-7" width="2" height="6" rx="1" fill="#B8860B"/></g>`;
    }
    w.contributionDays.forEach((d) => {
      const lv = t.cells[LEVEL[d.contributionLevel] ?? 0];
      const anim = busy && d.contributionCount > 0 ? ` style="--l:${lv};animation-name:w${i}"` : '';
      cells += `<rect class="c" x="${x}" y="${d.weekday * STEP}" width="${CELL}" height="${CELL}" rx="2" fill="${lv}"${anim}/>`;
    });
  });
  // one hop under every busy week: up fast, down fast
  let hop = '0%{transform:translateY(0)}';
  for (const p of jumps) hop += `${f(p - 0.9)}%{transform:translateY(0)}${f(p)}%{transform:translateY(-18px)}${f(p + 0.9)}%{transform:translateY(0)}`;
  hop += '100%{transform:translateY(0)}';
  // during each hop the swinging arm hides and the raised arm shows, so his hand hits the squares
  let up = '0%{opacity:0}', dn = '0%{opacity:1}';
  for (const p of jumps) { up += `${f(p - 0.7)}%{opacity:1}${f(p + 0.7)}%{opacity:0}`; dn += `${f(p - 0.7)}%{opacity:0}${f(p + 0.7)}%{opacity:1}`; }
  const reachCss = reaches ? `.up,.dn{animation-duration:${LOOP}s;animation-timing-function:step-end;animation-iteration-count:infinite}.up{opacity:0;animation-name:up}.dn{animation-name:dn}@keyframes up{${up}}@keyframes dn{${dn}}` : '';
  const run = `@keyframes run{0%{transform:translateX(-30px)}${runEnd}%{transform:translateX(${W + 30}px)}${runEnd + 0.01}%,100%{transform:translateX(-60px)}}`;
  const book = PERSON ? waddle() : FRAMES ? flipBook() : null, me = book ? book.me : cartoonVan(mode), scale = book ? 1 : 0.6;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-16 -48 ${W + 32} ${groundY + 80}" width="${W + 32}" height="${groundY + 80}">
<desc>Runner game: a cartoon Van jumps under each busy week and the squares pop out as coins. ${cal.totalContributions} contributions in the last year.</desc>
<style>
.c,.coin,.runner,.hop{animation-duration:${LOOP}s;animation-timing-function:linear;animation-iteration-count:infinite}
.coin{opacity:0}
.runner{animation-name:run}
.hop{animation-name:hop;animation-timing-function:ease-out}
${book ? book.css : ''}${reachCss}
.leg,.arm{transform-box:fill-box;transform-origin:50% 0;animation:swing .32s ease-in-out infinite alternate}
.leg.back,.arm.front{animation-direction:alternate-reverse}
@keyframes swing{from{transform:rotate(-28deg)}to{transform:rotate(28deg)}}
${run}@keyframes hop{${hop}}${css}
text{font:600 11px -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;fill:${t.text}}
</style>
${cells}
${coins}
<line x1="-8" y1="${groundY}" x2="${W + 8}" y2="${groundY}" stroke="${t.ground}" stroke-width="2" stroke-linecap="round"/>
<g class="runner"><g class="hop"><g transform="translate(0 ${groundY}) scale(${scale})">${me}</g></g></g>
<text x="${W}" y="${groundY + 22}" text-anchor="end">${cal.totalContributions} contributions, every one a coin</text>
</svg>`;
}

if (process.argv[1]?.endsWith("runner.mjs")) {
const { cal, out } = await load(process.argv.slice(2));
fs.mkdirSync(out, { recursive: true });
const NAME = process.env.NAME || 'runner';
fs.writeFileSync(path.join(out, NAME + '.svg'), svg(cal, 'light'));
fs.writeFileSync(path.join(out, NAME + '-dark.svg'), svg(cal, 'dark'));
console.log(`wrote runner.svg and runner-dark.svg, ${cal.weeks.length} weeks, ${cal.totalContributions} contributions`);
}
