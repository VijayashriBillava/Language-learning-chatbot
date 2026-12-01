/* ---------- Config ---------- */
const STORAGE_KEY = "kannada_trainer_full_v1";
const PASS_THRESHOLD = 0.8;
const XP_PER_PASS = 10;
const LEVEL_XP = 100;
const DAILY_GOAL = 5;
const DRAW_ALPHA_THRESHOLD = 30;
const OUTLINE_ALPHA_THRESHOLD = 80;

const ALPHABET = [
  { id: "a", char: "ಅ", name: "a", example: "ಅಮ್ಮ (amma) — mother" },
  { id: "aa", char: "ఆ", name: "ā", example: "ఆನೆ (āne) — elephant" },
  { id: "i", char: "ಇ", name: "i", example: "ಇಲಿ (ili) — rat" },
  { id: "ii", char: "ಈ", name: "ī", example: "ಈ (ī) — example" },
  { id: "u", char: "ಉ", name: "u", example: "ಉಡುಪು (uḍupu) — cloth" },
  { id: "uu", char: "ಊ", name: "ū", example: "ಊಟ (ūṭa) — meal" },
  { id: "ru", char: "ಋ", name: "ṛ", example: "ಋತು (ṛtu) — season" },
  { id: "e", char: "ಎ", name: "e", example: "ಎದೆ (ede) — chest" },
  { id: "ee", char: "ಏ", name: "ē", example: "ಏನ (ēna) — what" },
  { id: "ai", char: "ಐ", name: "ai", example: "ಐದು (aidu) — five" },
  { id: "o", char: "ಒ", name: "o", example: "ಒಂಟಿ (oṇṭi) — camel" },
  { id: "oo", char: "ಓ", name: "ō", example: "ಓದು (ōdu) — read" },
  { id: "au", char: "ಔ", name: "au", example: "ಔಷಧಿ (auṣadhi) — medicine" },
  { id: "ka", char: "ಕ", name: "ka", example: "ಕಾಯಿ (kāyi) — fruit" },
  { id: "kha", char: "ಖ", name: "kha", example: "ಖಡ್ಗ (khaḍga) — sword" },
  { id: "ga", char: "ಗ", name: "ga", example: "ಗೋವು (gōvu) — cow" },
  { id: "gha", char: "ಘ", name: "gha", example: "ಘಂಟೆ (ghaṇṭe) — bell" },
  { id: "nga", char: "ಙ", name: "ṅa", example: "ಙ (rare)" },
  { id: "ca", char: "ಚ", name: "ca", example: "ಚಿಕ್ಕ (cikka) — small" },
  { id: "cha", char: "ಛ", name: "cha", example: "ಛತ್ರ (chhatra) — umbrella" },
  { id: "ja", char: "ಜ", name: "ja", example: "ಜೀನು (jīnu) — garment" },
  { id: "jha", char: "ಝ", name: "jha", example: "ಝಾಲ (jhaala) — net" },
  { id: "nya", char: "ಞ", name: "ña", example: "ಞ (rare)" },
  { id: "tta", char: "ಟ", name: "ṭa", example: "ಟಬ (ṭaba) — example" },
  { id: "ttha", char: "ಠ", name: "ṭha", example: "ಠ (rare)" },
  { id: "dda", char: "ಡ", name: "ḍa", example: "ಡ (example)" },
  { id: "ddha", char: "ಢ", name: "ḍha", example: "ಢ (rare)" },
  { id: "nna", char: "ಣ", name: "ṇa", example: "ಣ (rare)" },
  { id: "ta", char: "ತ", name: "ta", example: "ತಾಯಿ (tāyi) — mother" },
  { id: "tha", char: "ಥ", name: "tha", example: "ಥ (example)" },
  { id: "da", char: "ದ", name: "da", example: "ದಾರಿ (dāri) — path" },
  { id: "dha", char: "ಧ", name: "dha", example: "ಧರ್ಮ (dharma) — duty" },
  { id: "na", char: "ನ", name: "na", example: "ನರಿ (nari) — fox" },
  { id: "pa", char: "ಪ", name: "pa", example: "ಪತ್ರ (patra) — letter" },
  { id: "pha", char: "ಫ", name: "pha", example: "ಫೋಟೋ (phōṭō) — photo" },
  { id: "ba", char: "ಬ", name: "ba", example: "ಬೆಟ್ಟ (beṭṭa) — hill" },
  { id: "bha", char: "ಭ", name: "bha", example: "ಭಕ್ಷ್ಯ (bhakṣya) — food" },
  { id: "ma", char: "ಮ", name: "ma", example: "ಮನುಷ್ಯ (manuṣya) — person" },
  { id: "ya", char: "ಯ", name: "ya", example: "ಯಾನ (yāna) — vehicle" },
  { id: "ra", char: "ರ", name: "ra", example: "ರಾತ್ರಿ (rātri) — night" },
  { id: "la", char: "ಲ", name: "la", example: "ಲೋಕ (lōka) — world" },
  {
    id: "va",
    char: "ವ",
    name: "va",
    example: "ವಿದ್ಯುತ್ (vidyut) — electricity",
  },
  { id: "sha", char: "ಶ", name: "śa", example: "ಶಕ್ತಿ (śakti) — strength" },
  { id: "ssa", char: "ಷ", name: "ṣa", example: "ಷಟ್ಕೋನ (ṣaṭkōna) — hexagon" },
  { id: "sa", char: "ಸ", name: "sa", example: "ಸೂರ್ಯ (sūrya) — sun" },
  { id: "ha", char: "ಹ", name: "ha", example: "ಹಸು (hasu) — cow" },
  { id: "lla", char: "ಳ", name: "ḷa", example: "ಳ (rare)" },
  { id: "ksha", char: "ಕ್ಷ", name: "kṣa", example: "ಕ್ಷಮೆ (kṣame) — pardon" },
  {
    id: "jnya",
    char: "ಜ್ಞ",
    name: "jña",
    example: "ಜ್ಞಾನ (jñāna) — knowledge",
  },
];

/* ---------- DOM ---------- */
const outlineCanvas = document.getElementById("outlineCanvas");
const drawCanvas = document.getElementById("drawCanvas");
const guideCanvas = document.getElementById("guideCanvas");
const confettiCanvas = document.getElementById("confettiCanvas");

const outlineCtx = outlineCanvas.getContext("2d", { alpha: true });
const drawCtx = drawCanvas.getContext("2d", { alpha: true });
const guideCtx = guideCanvas.getContext("2d", { alpha: true });
const confettiCtx = confettiCanvas.getContext("2d", { alpha: true });

const flashGlyph = document.getElementById("flashGlyph");
const glyphName = document.getElementById("glyphName");
const glyphExample = document.getElementById("glyphExample");

const prevBtn = document.getElementById("prevBtn");
const nextBtn = document.getElementById("nextBtn");
const guideBtn = document.getElementById("guideBtn");
const speakBtn = document.getElementById("speakBtn");
const clearBtn = document.getElementById("clearBtn");
const checkBtn = document.getElementById("checkBtn");
const resetBtn = document.getElementById("resetBtn");
const retryBtn = document.getElementById("retryBtn");
const chestBtn = document.getElementById("chestBtn");
const exportBtn = document.getElementById("exportBtn");
const importBtn = document.getElementById("importBtn");

const meterFill = document.getElementById("meterFill");
const accuracyText = document.getElementById("accuracyText");
const attemptsEl = document.getElementById("attempts");
const overview = document.getElementById("overview");
const unlockedCount = document.getElementById("unlockedCount");
const badgesEl = document.getElementById("badges");
const badgeList = document.getElementById("badgeList");
const streakEl = document.getElementById("streak");
const xpVal = document.getElementById("xpVal");
const xpFill = document.getElementById("xpFill");
const dailyGoalEl = document.getElementById("dailyGoal");
const dailyDoneEl = document.getElementById("dailyDone");
const popupSlot = document.getElementById("popupSlot");

/* ---------- Offscreen ---------- */
const off = document.createElement("canvas");
const offCtx = off.getContext("2d", { alpha: true });

/* ---------- State ---------- */
let state = loadState();
let currentIndex = state.currentIndex || 0;
let dpr = Math.min(window.devicePixelRatio || 1, 2);
let outlineMask = null;

/* ---------- Init ---------- */
(async function init() {
  await document.fonts.ready;
  setupCanvases();
  bindUI();
  ensureProgress();
  loadIndex();
  window.addEventListener("resize", () => {
    setupCanvases();
    renderOutline();
  });
})();

/* ---------- Persistence ---------- */
function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) return JSON.parse(raw);
  } catch (e) {
    console.warn(e);
  }
  return {
    perLetter: {},
    unlockedIds: [],
    xp: 0,
    streak: { count: 0, lastDate: null },
    daily: { date: null, done: 0 },
    badges: {},
    currentIndex: 0,
  };
}
function saveState() {
  state.currentIndex = currentIndex;
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  updateXPUI();
  renderProgressPanel();
}

/* ---------- Canvases ---------- */
function setupCanvases() {
  const rect = outlineCanvas.parentElement.getBoundingClientRect();
  const cssW = Math.round(rect.width);
  const cssH = Math.round(rect.height);
  dpr = Math.min(window.devicePixelRatio || 1, 2);
  [outlineCanvas, drawCanvas, guideCanvas, confettiCanvas].forEach((c) => {
    c.width = Math.round(cssW * dpr);
    c.height = Math.round(cssH * dpr);
    c.style.width = cssW + "px";
    c.style.height = cssH + "px";
  });
  outlineCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
  drawCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
  guideCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
  confettiCtx.setTransform(dpr, 0, 0, dpr, 0, 0);

  off.width = outlineCanvas.width;
  off.height = outlineCanvas.height;
  offCtx.setTransform(1, 0, 0, 1, 0, 0);
}

/* ---------- Ensure progress exists ---------- */
function ensureProgress() {
  ALPHABET.forEach((a) => {
    if (!state.perLetter[a.id])
      state.perLetter[a.id] = {
        best: 0,
        attempts: 0,
        unlocked: false,
        cleared: false,
      };
  });
  if (!state.perLetter[ALPHABET[0].id].unlocked) {
    state.perLetter[ALPHABET[0].id].unlocked = true;
    state.unlockedIds.push(ALPHABET[0].id);
  }
  saveState();
}

/* ---------- UI binding ---------- */
function bindUI() {
  prevBtn.onclick = () => {
    currentIndex = Math.max(0, currentIndex - 1);
    loadIndex();
  };
  nextBtn.onclick = () => {
    currentIndex = Math.min(ALPHABET.length - 1, currentIndex + 1);
    loadIndex();
  };
  guideBtn.onclick = playGuide;
  speakBtn.onclick = speakCurrent;
  clearBtn.onclick = () => clearDrawing(true);
  checkBtn.onclick = finalizeAttempt;
  resetBtn.onclick = resetAll;
  retryBtn.onclick = retryMistakes;
  chestBtn.onclick = openChest;
  exportBtn.onclick = exportState;
  importBtn.onclick = importState;
  installPointerHandlers();
}

/* ---------- Load letter ---------- */
function loadIndex() {
  const a = ALPHABET[currentIndex];
  flashGlyph.textContent = a.char;
  glyphName.textContent = `${a.char} — ${a.name}`;
  glyphExample.textContent = a.example;
  renderOutline();
  buildOutlineMask(a.char);
  const p = state.perLetter[a.id];
  attemptsEl.textContent = p.attempts || 0;
  meterFill.style.width = Math.round((p.best || 0) * 100) + "%";
  accuracyText.textContent = Math.round((p.best || 0) * 100) + "%";
  updateXPUI();
  renderProgressPanel();
  nextBtn.disabled = !state.perLetter[a.id].unlocked;
  prevBtn.disabled = currentIndex === 0;
  saveState();
}

/* ---------- Outline + mask ---------- */
function renderOutline(show = true) {
  outlineCtx.clearRect(
    0,
    0,
    outlineCanvas.width / dpr,
    outlineCanvas.height / dpr
  );
  outlineCtx.save();
  outlineCtx.globalAlpha = show ? 0.26 : 0.0;
  outlineCtx.fillStyle = "#000";
  outlineCtx.textAlign = "center";
  outlineCtx.textBaseline = "middle";
  const size =
    (Math.min(outlineCanvas.width, outlineCanvas.height) * 0.72) / dpr;
  outlineCtx.font = `bold ${size}px 'TungaLocal', 'Noto Sans Kannada'`;
  outlineCtx.fillText(
    ALPHABET[currentIndex].char,
    outlineCanvas.width / dpr / 2,
    outlineCanvas.height / dpr / 2
  );
  outlineCtx.restore();
}

function buildOutlineMask(glyph) {
  offCtx.clearRect(0, 0, off.width, off.height);
  offCtx.save();
  offCtx.fillStyle = "#000";
  offCtx.textAlign = "center";
  offCtx.textBaseline = "middle";
  const size = Math.min(off.width, off.height) * 0.72;
  offCtx.font = `bold ${size}px 'TungaLocal', 'Noto Sans Kannada'`;
  offCtx.fillText(glyph, off.width / 2, off.height / 2);
  offCtx.restore();
  const img = offCtx.getImageData(0, 0, off.width, off.height);
  const cssW = Math.round(off.width / dpr);
  const cssH = Math.round(off.height / dpr);
  outlineMask = new Uint8ClampedArray(cssW * cssH);
  for (let cy = 0; cy < cssH; cy++) {
    for (let cx = 0; cx < cssW; cx++) {
      const px = Math.floor(cx * dpr + dpr / 2);
      const py = Math.floor(cy * dpr + dpr / 2);
      const idx = (py * off.width + px) * 4;
      outlineMask[cy * cssW + cx] =
        img.data[idx + 3] > OUTLINE_ALPHA_THRESHOLD ? 1 : 0;
    }
  }
}

/* ---------- Drawing handlers ---------- */
let userPoints = [];
function installPointerHandlers() {
  let drawing = false,
    last = null;
  function getPos(e) {
    const r = drawCanvas.getBoundingClientRect();
    const clientX = e.clientX ?? (e.touches && e.touches[0].clientX);
    const clientY = e.clientY ?? (e.touches && e.touches[0].clientY);
    return { x: clientX - r.left, y: clientY - r.top };
  }
  function start(e) {
    e.preventDefault();
    if (guidePlaying) return;
    drawing = true;
    last = getPos(e);
    userPoints.push(last);
    drawCtx.save();
    drawCtx.lineWidth = 14;
    drawCtx.lineCap = "round";
    drawCtx.lineJoin = "round";
    drawCtx.strokeStyle = "#0b1220";
    drawCtx.beginPath();
    drawCtx.moveTo(last.x, last.y);
    drawCtx.lineTo(last.x + 0.1, last.y + 0.1);
    drawCtx.stroke();
    drawCtx.restore();
  }
  function move(e) {
    if (!drawing) return;
    e.preventDefault();
    const p = getPos(e);
    userPoints.push(p);
    drawCtx.save();
    drawCtx.lineWidth = 14;
    drawCtx.lineCap = "round";
    drawCtx.lineJoin = "round";
    drawCtx.strokeStyle = "#0b1220";
    drawCtx.beginPath();
    drawCtx.moveTo(last.x, last.y);
    drawCtx.lineTo(p.x, p.y);
    drawCtx.stroke();
    drawCtx.restore();
    last = p;
  }
  function end(e) {
    if (!drawing) return;
    drawing = false;
    last = null;
    computeCoverage(false);
  }
  drawCanvas.addEventListener("pointerdown", start);
  window.addEventListener("pointermove", move);
  window.addEventListener("pointerup", end);
  drawCanvas.addEventListener("touchstart", start, { passive: false });
  drawCanvas.addEventListener("touchmove", move, { passive: false });
  drawCanvas.addEventListener("touchend", end);
}

/* ---------- Clear ---------- */
function clearDrawing(keepOutline = false) {
  userPoints = [];
  drawCtx.clearRect(0, 0, drawCanvas.width / dpr, drawCanvas.height / dpr);
  guideCtx.clearRect(0, 0, guideCanvas.width / dpr, guideCanvas.height / dpr);
  if (keepOutline) renderOutline(true);
}

function computeMasks() {
  if (!outlineMask) return null;
  const cssW = Math.round(outlineCanvas.width / dpr);
  const cssH = Math.round(outlineCanvas.height / dpr);
  const drawImg = drawCtx.getImageData(
    0,
    0,
    drawCanvas.width / dpr,
    drawCanvas.height / dpr
  );
  const drawMask = new Uint8ClampedArray(cssW * cssH);
  for (let y = 0; y < cssH; y++) {
    for (let x = 0; x < cssW; x++) {
      const px = Math.floor(x * dpr + dpr / 2);
      const py = Math.floor(y * dpr + dpr / 2);
      const idx = (py * drawImg.width + px) * 4;
      const a = drawImg.data[idx + 3];
      drawMask[y * cssW + x] = a > DRAW_ALPHA_THRESHOLD ? 1 : 0;
    }
  }
  return { outlineMask, drawMask, width: cssW, height: cssH };
}

function computeCoverage() {
  const masks = computeMasks();
  if (!masks) {
    updateMeter(0);
    return 0;
  }
  const { outlineMask: om, drawMask: dm } = masks;
  let outlineCount = 0,
    covered = 0;
  for (let i = 0; i < om.length; i++) {
    if (om[i]) {
      outlineCount++;
      if (dm[i]) covered++;
    }
  }
  const cov = outlineCount ? covered / outlineCount : 0;
  updateMeter(cov);
  return cov;
}

/* ---------- Mistake highlight ---------- */
function highlightMistakes() {
  const masks = computeMasks();
  if (!masks) return;
  const { outlineMask: om, drawMask: dm, width: w, height: h } = masks;
  guideCtx.clearRect(0, 0, guideCanvas.width / dpr, guideCanvas.height / dpr);
  guideCtx.save();
  guideCtx.fillStyle = "rgba(255,64,64,0.65)";
  guideCtx.globalAlpha = 0.55;
  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      const idx = y * w + x;
      if (om[idx] && !dm[idx]) guideCtx.fillRect(x, y, 1, 1);
    }
  }
  guideCtx.restore();
}

/* ---------- UI updates ---------- */
function updateMeter(val) {
  meterFill.style.width = (val * 100).toFixed(0) + "%";
  accuracyText.textContent = (val * 100).toFixed(0) + "%";
}
function renderProgressPanel() {
  overview.innerHTML = "";
  let unlockedCountLocal = 0;
  ALPHABET.forEach((a) => {
    const p = state.perLetter[a.id];
    if (p && p.unlocked) unlockedCountLocal++;
    const div = document.createElement("div");
    div.className = "item";
    div.innerHTML = `<div style="display:flex;gap:8px;align-items:center"><div style="font-size:20px">${
      a.char
    }</div><div><div style="font-weight:700">${
      a.name
    }</div><div style="font-size:12px;color:${
      p && p.best >= PASS_THRESHOLD ? "#16a34a" : "#64748b"
    }">${Math.round((p.best || 0) * 100)}% • ${
      p.attempts || 0
    }</div></div></div><div style="text-align:right">${
      p && p.unlocked ? "<strong>Unlocked</strong>" : "Unlocked"
    }</div>`;
    overview.appendChild(div);
  });
  unlockedCount.textContent = unlockedCountLocal;
  badgeList.textContent = Object.values(state.badges).length
    ? Object.values(state.badges).join(", ")
    : "—";
  streakEl.textContent = state.streak.count || 0;
  dailyGoalEl.textContent = DAILY_GOAL;
  dailyDoneEl.textContent =
    state.daily.date === new Date().toISOString().slice(0, 10)
      ? state.daily.done || 0
      : 0;
}

function updateXPUI() {
  xpVal.textContent = state.xp || 0;
  const percent = Math.min(100, (state.xp || 0) % LEVEL_XP);
  xpFill.style.width = percent + "%";
}

/* ---------- Finalize attempt & unlock next (FIX) ---------- */
function finalizeAttempt() {
  const cov = computeCoverage();
  highlightMistakes();
  const cur = ALPHABET[currentIndex];
  const p = state.perLetter[cur.id];
  p.attempts = (p.attempts || 0) + 1;
  if (cov > (p.best || 0)) p.best = cov;
  if (cov >= PASS_THRESHOLD) {
    p.unlocked = true;
    p.cleared = true;
    if (!state.unlockedIds.includes(cur.id)) state.unlockedIds.push(cur.id);

    const prevXP = state.xp || 0;
    state.xp = (state.xp || 0) + XP_PER_PASS;
    const newXP = state.xp;
    const today = new Date().toISOString().slice(0, 10);
    if (state.daily.date !== today) {
      state.daily.date = today;
      state.daily.done = 1;
    } else state.daily.done = (state.daily.done || 0) + 1;

    updateStreak();

    if (currentIndex < ALPHABET.length - 1) {
      const next = ALPHABET[currentIndex + 1];
      state.perLetter[next.id].unlocked = true;
      if (!state.unlockedIds.includes(next.id)) state.unlockedIds.push(next.id);
    }

    const prevLevel = Math.floor(prevXP / LEVEL_XP);
    const newLevel = Math.floor(newXP / LEVEL_XP);
    if (newLevel > prevLevel) {
      showPopup(`Level up! 🎉 Level ${newLevel}`);
      playToneSuccess();
      triggerConfetti();
    } else {
      playToneSuccess();
    }

    showPopup("✓ Level Cleared!");
    triggerConfetti();

    setTimeout(() => {
      if (
        currentIndex < ALPHABET.length - 1 &&
        state.perLetter[ALPHABET[currentIndex + 1].id].unlocked
      ) {
        currentIndex++;
      }
      loadIndex();
    }, 900);
  } else {
    playToneFail();
    showPopup("Keep trying — you're close!");
  }
  state.perLetter[cur.id] = p;
  saveState();
  renderProgressPanel();
}

let guidePlaying = false;
async function playGuide() {
  if (guidePlaying) return;
  guidePlaying = true;
  guideCtx.clearRect(0, 0, guideCanvas.width / dpr, guideCanvas.height / dpr);
  const steps = 22;
  for (let s = 1; s <= steps; s++) {
    guideCtx.clearRect(0, 0, guideCanvas.width / dpr, guideCanvas.height / dpr);
    guideCtx.save();
    guideCtx.globalAlpha = 0.06 + (s / steps) * 0.26;
    guideCtx.fillStyle = "#000";
    guideCtx.textAlign = "center";
    guideCtx.textBaseline = "middle";
    const size = (Math.min(guideCanvas.width, guideCanvas.height) * 0.72) / dpr;
    guideCtx.font = `bold ${size}px 'TungaLocal', 'Noto Sans Kannada'`;
    guideCtx.fillText(
      ALPHABET[currentIndex].char,
      guideCanvas.width / dpr / 2,
      guideCanvas.height / dpr / 2
    );
    guideCtx.restore();
    await sleep(20);
  }
  await tracerAlongMask();
  guidePlaying = false;
}

async function tracerAlongMask() {
  if (!outlineMask) return;
  const cssW = Math.round(outlineCanvas.width / dpr);
  const cssH = Math.round(outlineCanvas.height / dpr);
  const pts = [];
  for (let y = 0; y < cssH; y += Math.max(1, Math.floor(cssH / 120))) {
    for (let x = 0; x < cssW; x += Math.max(1, Math.floor(cssW / 120))) {
      if (outlineMask[y * cssW + x]) pts.push({ x, y });
    }
  }
  if (!pts.length) return;
  const steps = Math.min(220, pts.length);
  for (let i = 0; i < steps; i++) {
    const p = pts[Math.floor((i * pts.length) / steps)];
    guideCtx.clearRect(0, 0, guideCanvas.width / dpr, guideCanvas.height / dpr);
    guideCtx.save();
    guideCtx.fillStyle = "rgba(0,0,0,0.28)";
    guideCtx.beginPath();
    guideCtx.arc(p.x, p.y, 7, 0, Math.PI * 2);
    guideCtx.fill();
    guideCtx.restore();
    await sleep(12);
  }
  guideCtx.clearRect(0, 0, guideCanvas.width / dpr, guideCanvas.height / dpr);
}

/* ---------- Speech (female preference) ---------- */
function speakCurrent() {
  const a = ALPHABET[currentIndex];
  const text = `${a.char}. ${a.example}`;
  const ut = new SpeechSynthesisUtterance(text);
  ut.lang = "kn-IN";
  ut.rate = 0.95;
  ut.pitch = 1;
  const voices = window.speechSynthesis.getVoices();
  let chosen = null;
  for (const v of voices) {
    if (
      /female|femi|woman|female/i.test(v.name) ||
      /female|femi|woman/i.test(v.voiceURI)
    ) {
      chosen = v;
      break;
    }
  }
  if (!chosen) {
    // fallback: pick first kn-IN if exists
    chosen =
      voices.find((v) => /kn|kannada/i.test(v.lang)) ||
      voices.find((v) => v.name && /female/i.test(v.name));
  }
  if (chosen) ut.voice = chosen;
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(ut);
}

/* ---------- Confetti & tones ---------- */
function triggerConfetti() {
  confettiCanvas.style.display = "block";
  confettiCtx.clearRect(
    0,
    0,
    confettiCanvas.width / dpr,
    confettiCanvas.height / dpr
  );
  const w = confettiCanvas.width / dpr,
    h = confettiCanvas.height / dpr;
  const pieces = [];
  for (let i = 0; i < 100; i++) {
    pieces.push({
      x: w / 2 + (Math.random() - 0.5) * 240,
      y: h / 2 + (Math.random() - 0.5) * 80,
      vx: (Math.random() - 0.5) * 6,
      vy: Math.random() * -8 - 2,
      life: Math.random() * 120 + 40,
      w: Math.random() * 10 + 6,
      h: Math.random() * 4 + 2,
      rot: Math.random() * 360,
      color: ["#34d399", "#60a5fa", "#f472b6", "#fbbf24", "#fb923c"][
        Math.floor(Math.random() * 5)
      ],
    });
  }
  let t = 0;
  function step() {
    confettiCtx.clearRect(
      0,
      0,
      confettiCanvas.width / dpr,
      confettiCanvas.height / dpr
    );
    for (const p of pieces) {
      p.vy += 0.25;
      p.x += p.vx;
      p.y += p.vy;
      p.rot += 6;
      confettiCtx.save();
      confettiCtx.translate(p.x, p.y);
      confettiCtx.rotate((p.rot * Math.PI) / 180);
      confettiCtx.fillStyle = p.color;
      confettiCtx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
      confettiCtx.restore();
      p.life--;
    }
    t++;
    if (t < 160) requestAnimationFrame(step);
    else {
      confettiCtx.clearRect(
        0,
        0,
        confettiCanvas.width / dpr,
        confettiCanvas.height / dpr
      );
      confettiCanvas.style.display = "none";
    }
  }
  step();
}
function playToneSuccess() {
  beep(880, 0.06);
  setTimeout(() => beep(660, 0.08), 70);
}
function playToneFail() {
  beep(220, 0.12);
}
function beep(freq = 440, dur = 0.12) {
  try {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const o = ctx.createOscillator();
    const g = ctx.createGain();
    o.type = "sine";
    o.frequency.value = freq;
    o.connect(g);
    g.connect(ctx.destination);
    g.gain.value = 0.0001;
    o.start();
    g.gain.exponentialRampToValueAtTime(0.12, ctx.currentTime + 0.01);
    g.gain.exponentialRampToValueAtTime(0.00001, ctx.currentTime + dur);
    o.stop(ctx.currentTime + dur + 0.02);
  } catch (e) {}
}

function openChest() {
  const today = new Date().toISOString().slice(0, 10);
  let msg = "Chest empty — come back later";
  if (state.daily.date === today && (state.daily.done || 0) >= DAILY_GOAL) {
    state.xp = (state.xp || 0) + 20;
    state.badges["daily-chest"] = "Daily Chest";
    msg = "Chest opened! +20 XP";
    saveState();
    updateXPUI();
    renderProgressPanel();
    triggerConfetti();
    playToneSuccess();
  } else {
    msg = "Complete daily goal to open chest";
    playToneFail();
  }
  showPopup(msg);
}

/* ---------- Progress UI ---------- */
function renderProgressPanel() {
  overview.innerHTML = "";
  let unlockedCountLocal = 0;
  ALPHABET.forEach((a) => {
    const p = state.perLetter[a.id];
    if (p && p.unlocked) unlockedCountLocal++;
    const div = document.createElement("div");
    div.className = "item";
    div.innerHTML = `<div style="display:flex;gap:8px;align-items:center"><div style="font-size:20px">${
      a.char
    }</div><div><div style="font-weight:700">${
      a.name
    }</div><div style="font-size:12px;color:${
      p && p.best >= PASS_THRESHOLD ? "#16a34a" : "#64748b"
    }">${Math.round((p.best || 0) * 100)}% • ${
      p.attempts || 0
    }</div></div></div><div style="text-align:right">${
      p && p.unlocked ? "<strong>Unlocked</strong>" : "Unlocked"
    }</div>`;
    overview.appendChild(div);
  });
  unlockedCount.textContent = unlockedCountLocal;
  badgeList.textContent = Object.values(state.badges).length
    ? Object.values(state.badges).join(", ")
    : "—";
  streakEl.textContent = state.streak.count || 0;
  dailyGoalEl.textContent = DAILY_GOAL;
  dailyDoneEl.textContent =
    state.daily.date === new Date().toISOString().slice(0, 10)
      ? state.daily.done || 0
      : 0;
}
function updateXPUI() {
  xpVal.textContent = state.xp || 0;
  const percent = Math.min(100, (state.xp || 0) % LEVEL_XP);
  xpFill.style.width = percent + "%";
}

/* ---------- Popup ---------- */
function showPopup(txt, ms = 1600) {
  const el = document.createElement("div");
  el.className = "level-cleared-popup";
  el.innerText = txt;
  popupSlot.appendChild(el);
  setTimeout(() => el.remove(), ms);
}

/* ---------- Retry, Export, Import, Reset ---------- */
function retryMistakes() {
  const bad = ALPHABET.find(
    (a) => (state.perLetter[a.id].best || 0) < PASS_THRESHOLD
  );
  if (!bad) {
    showPopup("No mistakes — all passed");
    return;
  }
  currentIndex = ALPHABET.findIndex((a) => a.id === bad.id);
  loadIndex();
}
function exportState() {
  const blob = new Blob([JSON.stringify(state, null, 2)], {
    type: "application/json",
  });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "kannada_progress.json";
  a.click();
  URL.revokeObjectURL(url);
}
function importState() {
  const inp = document.createElement("input");
  inp.type = "file";
  inp.accept = "application/json";
  inp.onchange = (e) => {
    const f = e.target.files[0];
    if (!f) return;
    const r = new FileReader();
    r.onload = (ev) => {
      try {
        const obj = JSON.parse(ev.target.result);
        if (obj.perLetter) {
          state = obj;
          saveState();
          renderProgressPanel();
          loadIndex();
          showPopup("Imported");
        } else showPopup("Invalid file");
      } catch (err) {
        showPopup("Import failed");
      }
    };
    r.readAsText(f);
  };
  inp.click();
}
function resetAll() {
  if (!confirm("Reset all progress?")) return;
  localStorage.removeItem(STORAGE_KEY);
  state = loadState();
  ensureProgress();
  currentIndex = 0;
  loadIndex();
  showPopup("Progress reset");
}

/* ---------- Streak ---------- */
function updateStreak() {
  const today = new Date().toISOString().slice(0, 10);
  if (state.streak.lastDate === today) return;
  if (!state.streak.lastDate) state.streak.count = 1;
  else {
    const last = new Date(state.streak.lastDate + "T00:00:00");
    const diff = Math.floor(
      (new Date(today + "T00:00:00") - last) / (1000 * 60 * 60 * 24)
    );
    if (diff === 1) state.streak.count = (state.streak.count || 0) + 1;
    else state.streak.count = 1;
  }
  state.streak.lastDate = today;
}

/* ---------- Utilities ---------- */
function sleep(ms) {
  return new Promise((r) => setTimeout(r, ms));
}
window.addEventListener("beforeunload", () =>
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state))
);

/* ---------- loadIndex & compute coverage wrapper ---------- */
function loadIndex() {
  const letter = ALPHABET[currentIndex];
  flashGlyph.textContent = letter.char;
  drawCanvas
    .getContext("2d")
    .clearRect(0, 0, drawCanvas.width, drawCanvas.height);

  glyphName.textContent = `${letter.char} — ${letter.name}`;
  glyphExample.textContent = letter.example;
  renderOutline();
  buildOutlineMask(letter.char);
  const p = state.perLetter[letter.id] || {
    best: 0,
    attempts: 0,
    unlocked: true,
  };
  attemptsEl.textContent = p.attempts || 0;
  meterFill.style.width = Math.round((p.best || 0) * 100) + "%";
  accuracyText.textContent = Math.round((p.best || 0) * 100) + "%";
  nextBtn.enabled = !p.unlocked;
  prevBtn.enabled = currentIndex === 0;
  updateXPUI();
  renderProgressPanel();
  saveState();
}

/* ---------- helper: saveState exposed ---------- */
function saveState() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  updateXPUI();
  renderProgressPanel();
}
function loadNewLetter(newLetter) {
  currentLetter = newLetter;

  // Update letter on screen
  document.getElementById("letterDisplay").innerText = currentLetter;

  // Clear drawing
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  // Clear mistake highlights
  const highlighted = document.querySelectorAll(".highlight-mistake");
  highlighted.forEach((e) => e.classList.remove("highlight-mistake"));

  // Reset accuracy score
  accuracy = 0;
  document.getElementById("accuracyDisplay").innerText = "Accuracy: 0%";

  // Reset success message
  document.getElementById("levelStatus").innerText = "";

  // Reset internal tracking data if any
  drawnPoints = [];
  mistakeCount = 0;
}

/* ---------- expose state for debug ---------- */
window.trainerState = state;
