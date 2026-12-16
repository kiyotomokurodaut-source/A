{
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const POS = {'動':'動詞','名':'名詞','形':'形容詞','副':'副詞','前':'前置詞','接':'接続詞','助':'助動詞'};
const STAGES = [
  {n:1, t:'Stage 1 基礎', d:'共通テスト・日東駒専の土台'},
  {n:2, t:'Stage 2 標準', d:'MARCH・関関同立の合格ライン'},
  {n:3, t:'Stage 3 発展', d:'MARCH上位・地方国公立で差がつく'},
  {n:4, t:'Stage 4 難関', d:'早慶・難関国公立の長文に出る'}
];
const GAP = [0, 1, 3, 7, 14, 30, 60, 120];   // 箱ごとの次回までの日数
const MASTER = 4;                             // この箱以上を「覚えた」
const SVG_SPK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/></svg>';

let W = [], byWord = new Map();
const today = () => { const d = new Date(); return Math.floor((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate())) / 864e5); };

/* ---------- 保存 ---------- */
const store = {
  get(k, def) { try { const v = localStorage.getItem('kami3000.' + k); return v == null ? def : JSON.parse(v); } catch { return def; } },
  set(k, v) { try { localStorage.setItem('kami3000.' + k, JSON.stringify(v)); } catch {} }
};
let S = Object.assign({newN: 20, auto: true, exAuto: false, rate: 0.9, voice: '', stage: 1}, store.get('settings', {}));
// P[word] = [箱, 次回日, 間違い回数, 正解回数]
let P = store.get('progress', {});
let meta = Object.assign({updated: 0, days: []}, store.get('meta', {}));
const saveSettings = () => store.set('settings', S);
function saveProgress() {
  meta.updated = Date.now();
  const t = today();
  if (!meta.days.includes(t)) { meta.days.push(t); meta.days = meta.days.slice(-400); }
  store.set('progress', P); store.set('meta', meta);
  sync.push();
}
const st = w => P[w] || null;
const status = w => { const p = P[w]; if (!p) return 'n'; if (p[0] >= MASTER) return 'm'; return 'l'; };
const isWeak = w => { const p = P[w]; return p && p[2] > 0 && p[2] >= p[3] / 2 && p[0] < MASTER; };

/* ---------- 同期（Claude上で開いた時だけ） ---------- */
const sync = {
  db: null, doc: null, busy: false, again: false, timer: 0,
  async init() {
    try {
      if (!window.claude || !window.claude.use) return;
      const [db, user] = await Promise.all([window.claude.use('db'), window.claude.use('user')]);
      if (!db || !user) return;
      const id = await user.id();
      if (!id) return;
      const doc = db.doc('data/users/' + id + '/progress');
      const snap = await doc.get();
      // 読み込みが返ってから書き込みを有効にする（未読のまま上書きしないため）
      this.db = db; this.doc = doc;
      if (snap.exists) {
        const r = snap.data();
        if ((r.updated || 0) > meta.updated && r.p) {
          P = JSON.parse(r.p); meta = Object.assign({updated: 0, days: []}, JSON.parse(r.m || '{}'));
          store.set('progress', P); store.set('meta', meta);
          render();
        } else if ((r.updated || 0) < meta.updated) this.push(true);
      } else if (meta.updated) this.push(true);
      $('syncNote').textContent = 'Claudeのアカウントで学習記録を同期しています。';
    } catch (e) { this.db = null; }
  },
  push(now) {
    if (!this.doc) return;
    clearTimeout(this.timer);
    this.timer = setTimeout(() => this.write(), now ? 0 : 2500);
  },
  async write() {
    if (this.busy) { this.again = true; return; }
    this.busy = true;
    try { await this.doc.set({updated: meta.updated, p: JSON.stringify(P), m: JSON.stringify(meta)}); } catch (e) {}
    this.busy = false;
    if (this.again) { this.again = false; this.write(); }
  }
};

/* ---------- 音声 ---------- */
const speech = {
  voices: [], claudeTts: null,
  pick() {
    if (!('speechSynthesis' in window)) return null;
    const vs = speechSynthesis.getVoices();
    if (S.voice) { const v = vs.find(v => v.name === S.voice); if (v) return v; }
    const en = vs.filter(v => /^en[-_]US/i.test(v.lang));
    const pref = ['Samantha', 'Google US English', 'Microsoft Aria', 'Microsoft Jenny', 'Alex', 'Ava', 'Allison'];
    for (const p of pref) { const v = en.find(v => v.name.includes(p)); if (v) return v; }
    return en[0] || vs.find(v => /^en/i.test(v.lang)) || null;
  },
  say(text, rate, el) {
    text = text.replace(/\*/g, '');
    const r = (rate || 1) * S.rate;
    if ('speechSynthesis' in window && (this.pick() || !this.claudeTts)) {
      speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      const v = this.pick(); if (v) u.voice = v;
      u.lang = v ? v.lang : 'en-US'; u.rate = r;
      if (el) { el.classList.add('playing'); u.onend = u.onerror = () => el.classList.remove('playing'); }
      speechSynthesis.speak(u);
    } else if (this.claudeTts) {
      this.claudeTts.speak(text, {language: 'en', rate: Math.min(1.5, Math.max(0.7, r))}).catch(() => {});
    }
  },
  fillVoices() {
    if (!('speechSynthesis' in window)) return;
    const sel = $('sVoice');
    const vs = speechSynthesis.getVoices().filter(v => /^en/i.test(v.lang));
    sel.innerHTML = '<option value="">自動（アメリカ英語）</option>' + vs.map(v => `<option value="${esc(v.name)}">${esc(v.name)}（${esc(v.lang)}）</option>`).join('');
    sel.value = S.voice;
  }
};
if ('speechSynthesis' in window) { speechSynthesis.onvoiceschanged = () => speech.fillVoices(); }

/* ---------- 出題 ---------- */
let Q = null;   // {list:[word...], i, right, wrong:Set, kind, answered}
const meanings = r => r[3].split('／').map(s => s.trim()).filter(Boolean);
const norm = s => s.replace(/（[^）]*）|\([^)]*\)/g, '').replace(/[〜～…・、。\s]/g, '').replace(/^(を|に|が|と|で|へ|から)/, '').replace(/(する|させる|される|な|だ|の|に|と|的)$/, '');
// 訳語の「形」：〜付きか、動詞・形容詞・副詞・名詞のどれに見えるか。
// 正解だけ形が違うと見た目で当たってしまうので、選択肢の形をそろえる。
const shapeCache = new Map();
function shapeOf(r) {
  if (shapeCache.has(r)) return shapeCache.get(r);
  const m = meanings(r)[0].replace(/（[^）]*）/g, '').split('・')[0].trim();
  const t = m.startsWith('〜') ? '~' : '';
  const k = t + (r[1][0] === '副' || /(に|て|と|ら|ず)$/.test(m) ? 'd' : /(る|う|く|ぐ|す|つ|ぬ|ぶ|む)$/.test(m) ? 'v' : /(い|な|の|的)$/.test(m) ? 'a' : 'n');
  shapeCache.set(r, k);
  return k;
}
function distractors(r) {
  const mine = meanings(r).map(norm);
  const pos = r[1][0], key = shapeOf(r);
  const pool = [];
  const near = W.filter(x => x !== r && Math.abs(x[7] - r[7]) <= 1 && shapeOf(x) === key);
  const wide = W.filter(x => x !== r && shapeOf(x) === key);
  const src = near.length > 40 ? near : wide.length > 40 ? wide : W.filter(x => x !== r && x[1][0] === pos);
  let guard = 0;
  while (pool.length < 3 && guard++ < 400) {
    const x = src[Math.floor(Math.random() * src.length)];
    const m = meanings(x)[0];
    const nm = norm(m);
    if (pool.some(p => p[0] === x[0] || norm(p[1]) === nm)) continue;
    if (mine.some(a => a && nm && (a.includes(nm) || nm.includes(a)))) continue;
    if (meanings(x).map(norm).some(a => mine.includes(a))) continue;
    pool.push([x[0], m]);
  }
  return pool.map(p => p[1]);
}
function shuffle(a) { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }

function dueList() {
  const t = today();
  return W.filter(r => { const p = P[r[0]]; return p && p[0] > 0 && p[1] <= t; })
          .sort((a, b) => P[a[0]][1] - P[b[0]][1]);
}
function newList(n) {
  const out = [];
  for (const s of [S.stage, 1, 2, 3, 4]) {
    for (const r of W) { if (out.length >= n) break; if (r[7] === s && !P[r[0]] && !out.includes(r)) out.push(r); }
    if (out.length >= n) break;
  }
  return out;
}
function startSession(kind) {
  let list;
  if (kind === 'weak') list = shuffle(W.filter(r => isWeak(r[0]))).slice(0, 30);
  else if (kind === 'test') list = shuffle(W.filter(r => r[7] === S.stage)).slice(0, 20);
  else {
    const due = dueList().slice(0, 120);
    const fresh = newList(S.newN);
    // 復習と新出を混ぜる（新出は少しずつ挟む）
    list = []; let i = 0, j = 0;
    while (i < due.length || j < fresh.length) {
      if (i < due.length) list.push(due[i++]);
      if (i < due.length) list.push(due[i++]);
      if (j < fresh.length) list.push(fresh[j++]);
    }
  }
  if (!list.length) { toast(kind === 'weak' ? '苦手な単語はありません' : '出せる単語がありません'); return; }
  Q = {list: list.map(r => r[0]), i: 0, right: 0, total: 0, miss: [], kind, firstTry: new Set()};
  show('vQuiz');
  ask();
}
function ask() {
  const w = Q.list[Q.i];
  const r = byWord.get(w);
  Q.cur = r; Q.answered = false; Q.ans = meanings(r)[0];
  const opts = shuffle([Q.ans, ...distractors(r)]);
  Q.opts = opts;
  $('qWord').textContent = r[0];
  $('qPos').textContent = r[1].split('・').map(p => POS[p] || p).join('・') + '　' + STAGES[r[7] - 1].t.split(' ')[0] + ' ' + r[7];
  $('choices').innerHTML = opts.map((o, k) => `<button class="choice" data-k="${k}"><kbd>${k + 1}</kbd><span>${esc(o)}</span></button>`).join('');
  $('after').hidden = true; $('dunno').hidden = false;
  $('qProg').style.width = (Q.i / Q.list.length * 100) + '%';
  $('qCount').textContent = (Q.i + 1) + ' / ' + Q.list.length;
  window.scrollTo(0, 0);
  if (S.auto) speech.say(r[0]);
}
function answer(k) {
  if (Q.answered) return;
  Q.answered = true;
  const r = Q.cur, w = r[0];
  const ok = k >= 0 && Q.opts[k] === Q.ans;
  [...$('choices').children].forEach((b, i) => {
    b.disabled = true;
    if (Q.opts[i] === Q.ans) b.classList.add('ok');
    else if (i === k) b.classList.add('ng');
  });
  $('dunno').hidden = true;
  const v = $('verdict');
  v.className = 'verdict ' + (ok ? 'ok' : 'ng');
  v.textContent = ok ? '正解' : (k < 0 ? '答え：' + Q.ans : '不正解');
  $('fluke').hidden = !ok;
  grade(w, ok);
  renderExplain(r);
  $('after').hidden = false;
  if (S.exAuto) setTimeout(() => speech.say(r[4], 1, $('eEx')), 50);
}
function grade(w, ok, undo) {
  const t = today();
  const first = !Q.firstTry.has(w);
  Q.firstTry.add(w);
  let p = P[w] ? P[w].slice() : [0, t, 0, 0];
  if (ok) {
    if (first) { p[0] = Math.min(GAP.length - 1, p[0] + 1); p[3]++; Q.right++; }
    else { p[0] = Math.max(p[0], 1); }
    p[1] = t + GAP[p[0]];
  } else {
    if (first) { p[2]++; Q.miss.push(w); }
    p[0] = 1; p[1] = t + 1;
    // セッション内でもう一度出す（4問後）
    const at = Math.min(Q.list.length, Q.i + 4);
    Q.list.splice(at, 0, w);
  }
  if (first) Q.total++;
  Q.lastPrev = [w, P[w] ? P[w].slice() : null];
  P[w] = p;
  saveProgress();
}
function fluke() {
  const [w, prev] = Q.lastPrev;
  if (prev) P[w] = prev; else delete P[w];
  Q.right--; Q.firstTry.delete(w); Q.total--;
  grade(w, false);
  $('fluke').hidden = true;
  $('verdict').className = 'verdict ng'; $('verdict').textContent = 'もう一度出します';
}
function renderExplain(r) {
  $('eCore').textContent = r[2];
  $('eTree').innerHTML = meanings(r).map(m => `<li>${esc(m)}</li>`).join('');
  const parts = r[4].split(/\*([^*]+)\*/);
  $('eEn').innerHTML = SVG_SPK + '<span>' + parts.map((s, i) => i % 2 ? `<mark>${esc(s)}</mark>` : esc(s)).join('') + '</span>';
  $('eJa').textContent = r[5];
  $('eNote').hidden = !r[6]; $('eNote').textContent = r[6] || '';
}
function next() {
  Q.i++;
  if (Q.i >= Q.list.length) return done();
  ask();
}
function done() {
  if (window.speechSynthesis) speechSynthesis.cancel();
  show('vDone');
  const pct = Q.total ? Math.round(Q.right / Q.total * 100) : 0;
  $('dScore').textContent = pct + '%';
  $('dMsg').textContent = `${Q.total}語中 ${Q.right}語を一発で正解。` + (pct >= 90 ? 'この調子です。' : pct >= 70 ? '間違えた単語は明日また出ます。' : '間違えた単語は明日から少しずつ出し直します。');
  const miss = [...new Set(Q.miss)];
  $('dMissH').hidden = !miss.length;
  $('dMiss').innerHTML = miss.map(w => { const r = byWord.get(w); return `<li><b>${esc(w)}</b><span>${esc(meanings(r).join('／'))}<br><span class="note">${esc(r[2])}</span></span></li>`; }).join('');
  render();
}

/* ---------- 画面 ---------- */
function show(id) {
  for (const v of ['vHome', 'vQuiz', 'vDone', 'vList', 'vSet']) $(v).hidden = v !== id;
  $('nHome').setAttribute('aria-current', ['vHome', 'vQuiz', 'vDone'].includes(id));
  $('nList').setAttribute('aria-current', id === 'vList');
  $('nSet').setAttribute('aria-current', id === 'vSet');
  document.body.dataset.view = id;
}
function streak() {
  const set = new Set(meta.days); let t = today(); if (!set.has(t)) t--;
  let n = 0; while (set.has(t)) { n++; t--; } return n;
}
function render() {
  if (!W.length) return;
  $('total').textContent = W.length;
  $('tDue').textContent = dueList().length;
  $('tNew').textContent = newList(S.newN).length;
  $('tStreak').textContent = streak();
  $('wN').textContent = W.filter(r => isWeak(r[0])).length;
  $('stages').innerHTML = STAGES.map(s => {
    const ws = W.filter(r => r[7] === s.n);
    const m = ws.filter(r => status(r[0]) === 'm').length, l = ws.filter(r => status(r[0]) === 'l').length;
    const pc = x => ws.length ? (x / ws.length * 100).toFixed(1) : 0;
    return `<button class="stage" data-s="${s.n}" aria-pressed="${S.stage === s.n}"><span><b>${s.t}</b><br><em>${s.d}</em></span><span class="n">${m}<span class="note"> / ${ws.length}</span></span><span class="bar"><i class="m" style="width:${pc(m)}%"></i><i class="l" style="width:${pc(l)}%"></i></span></button>`;
  }).join('');
  $('start').disabled = !(dueList().length || newList(1).length);
}

/* 一覧 */
let shown = 0;
function listRows() {
  const q = $('fq').value.trim().toLowerCase(), s = +$('fs').value, t = $('ft').value;
  return W.filter(r => (!s || r[7] === s) &&
    (!q || r[0].toLowerCase().includes(q) || r[3].includes(q) || r[2].includes(q)) &&
    (!t || (t === 'w' ? isWeak(r[0]) : status(r[0]) === t)));
}
function renderList(more) {
  const rows = listRows();
  shown = more ? shown + 100 : 100;
  $('lCount').textContent = rows.length + '語';
  $('list').innerHTML = rows.slice(0, shown).map(r => {
    const s = isWeak(r[0]) ? 'w' : status(r[0]);
    return `<li><button data-w="${esc(r[0])}"><span class="lw">${esc(r[0])}</span><span class="lm">${esc(meanings(r).join('／'))}</span><span class="dot ${s}"></span></button></li>`;
  }).join('');
  $('lMore').hidden = rows.length <= shown;
}
function openDetail(li, w) {
  const old = li.querySelector('.detail');
  if (old) { old.remove(); return; }
  const r = byWord.get(w);
  const parts = r[4].split(/\*([^*]+)\*/);
  const d = document.createElement('div');
  d.className = 'detail';
  d.innerHTML = `<p class="lbl">${esc(r[1].split('・').map(p => POS[p] || p).join('・'))}　コアイメージ</p><div class="core">${esc(r[2])}</div><ul class="tree">${meanings(r).map(m => `<li>${esc(m)}</li>`).join('')}</ul><button class="ex"><div class="en">${SVG_SPK}<span>${parts.map((s, i) => i % 2 ? `<mark>${esc(s)}</mark>` : esc(s)).join('')}</span></div><div class="ja">${esc(r[5])}</div></button>` + (r[6] ? `<div class="etym">${esc(r[6])}</div>` : '');
  d.querySelector('.ex').onclick = e => speech.say(r[4], 1, e.currentTarget);
  li.appendChild(d);
  speech.say(r[0]);
}

let toastT = 0;
function toast(m) { const t = $('toast'); t.textContent = m; t.hidden = false; clearTimeout(toastT); toastT = setTimeout(() => t.hidden = true, 2200); }

/* ---------- イベント ---------- */
$('qSpk').innerHTML = SVG_SPK;
$('nHome').onclick = () => { if (Q && !$('vQuiz').hidden) return; show('vHome'); render(); };
$('nList').onclick = () => { show('vList'); renderList(); };
$('nSet').onclick = () => { show('vSet'); speech.fillVoices(); };
$('start').onclick = () => startSession('srs');
$('weak').onclick = () => startSession('weak');
$('test').onclick = () => startSession('test');
$('dAgain').onclick = () => startSession(Q && Q.kind || 'srs');
$('dHome').onclick = () => { show('vHome'); render(); };
$('quit').onclick = () => { if (Q && Q.total) done(); else { show('vHome'); render(); } };
$('stages').onclick = e => { const b = e.target.closest('.stage'); if (!b) return; S.stage = +b.dataset.s; saveSettings(); render(); };
$('choices').onclick = e => { const b = e.target.closest('.choice'); if (b) answer(+b.dataset.k); };
$('dunno').onclick = () => answer(-1);
$('fluke').onclick = fluke;
$('nextBtn').onclick = next;
$('qSpk').onclick = () => speech.say(Q.cur[0]);
$('eEx').onclick = () => speech.say(Q.cur[4], 1, $('eEx'));
$('eSlow').onclick = () => speech.say(Q.cur[4], 0.7, $('eEx'));
$('fq').oninput = () => renderList(); $('fs').onchange = () => renderList(); $('ft').onchange = () => renderList();
$('lMore').onclick = () => renderList(true);
$('list').onclick = e => { const b = e.target.closest('button[data-w]'); if (b) openDetail(b.parentElement, b.dataset.w); };
$('sNew').value = String(S.newN); $('sAuto').checked = S.auto; $('sExAuto').checked = S.exAuto; $('sRate').value = S.rate; $('sRateV').textContent = '×' + S.rate;
$('sNew').onchange = e => { S.newN = +e.target.value; saveSettings(); };
$('sAuto').onchange = e => { S.auto = e.target.checked; saveSettings(); };
$('sExAuto').onchange = e => { S.exAuto = e.target.checked; saveSettings(); };
$('sRate').oninput = e => { S.rate = +e.target.value; $('sRateV').textContent = '×' + S.rate; saveSettings(); };
$('sVoice').onchange = e => { S.voice = e.target.value; saveSettings(); };
$('sTest').onclick = () => speech.say('Practice makes perfect.');
$('sReset').onclick = () => { $('resetAsk').hidden = false; };
$('resetNo').onclick = () => { $('resetAsk').hidden = true; };
$('resetYes').onclick = () => { P = {}; meta = {updated: Date.now(), days: []}; store.set('progress', P); store.set('meta', meta); sync.push(true); $('resetAsk').hidden = true; toast('学習記録を消しました'); render(); };
document.addEventListener('keydown', e => {
  if ($('vQuiz').hidden || e.target.tagName === 'INPUT') return;
  if (!Q.answered && /^[1-4]$/.test(e.key)) { answer(+e.key - 1); e.preventDefault(); }
  else if (!Q.answered && e.key === '0') answer(-1);
  else if (Q.answered && (e.key === 'Enter' || e.key === ' ')) { next(); e.preventDefault(); }
  else if (e.key === 's' || e.key === 'S') speech.say(Q.cur[0]);
  else if (Q.answered && (e.key === 'e' || e.key === 'E')) speech.say(Q.cur[4], 1, $('eEx'));
});

/* ---------- 読み込み ---------- */
$('fs').innerHTML += STAGES.map(s => `<option value="${s.n}">${esc(s.t)}</option>`).join('');
(async () => {
  try {
    // /eitango のように末尾の / なしで開かれても /eitango/words.json を読む
    let res = await fetch('words.json');
    const last = location.pathname.split('/').pop();
    if (!res.ok && last && !last.includes('.')) res = await fetch(last + '/words.json');
    if (!res.ok) throw new Error('HTTP ' + res.status);
    const reader = res.body.getReader();
    const chunks = []; let got = 0;
    for (;;) {
      const {done, value} = await reader.read();
      if (done) break;
      chunks.push(value); got += value.length;
      $('lp').textContent = Math.round(got / 1024) + ' KB';
    }
    const buf = new Uint8Array(got); let o = 0; for (const c of chunks) { buf.set(c, o); o += c.length; }
    W = JSON.parse(new TextDecoder().decode(buf));
  } catch (e) {
    $('loading').textContent = '単語データを読み込めませんでした。ページを開き直してください。';
    return;
  }
  for (const r of W) byWord.set(r[0], r);
  $('loading').hidden = true;
  show('vHome'); render();
  sync.init();
  if (window.claude && window.claude.use) window.claude.use('tts').then(t => { speech.claudeTts = t; }).catch(() => {});
})();
}
