// Números de Instagram de Café en tu Casa. Los datos llegan en data.json, que el equipo actualiza en cada mesa (lun, mié, vie).
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o }), pill = (label, color, { icon, font = 15, ...o }) => HStack({ spacing: 6, clip: "capsule", ...o }, icon ? Icon(icon, { font: 17, weight: "semibold", color }) : null, t(label, font, "semibold", { color, padding: { trailing: icon ? 4 : 0 } }));
  return { ground, well, ink, gray, accent, muted, t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    main: (label, action, args, o = {}) => Button({ action, args }, pill(label, ground, { height: 40, padding: { horizontal: 16 }, background: ink, ...o })),
    quiet: (label, action, args, o = {}) => Button({ action, args }, pill(label, ink, { height: 32, padding: { horizontal: 12 }, border: { color: { color: ink, opacity: 0.2 }, width: 1 }, ...o })),
    round: (icon, label, action, args, o = {}) => Button({ action, args }, Icon(icon, { label, font: 17, color: gray, width: 32, height: 32, ...o })),
    tile: (name, o = {}) => Icon(name, { font: 20, color: accent, width: 36, height: 36, background: well, cornerRadius: 12, ...o }),
    hero: (label, value, font = 34, o = {}) => VStack({ align: "leading", spacing: 2 }, t(label, 15, "regular", { color: gray }), t(value, font, "bold", { contentTransition: "numericText", accentable: true, ...o })),
    pair: (title, line, font = 15, o = {}) => VStack({ align: "leading", spacing: font > 13 ? 6 : 4, maxWidth: "infinity", frameAlign: "leading" }, t(title, font, "semibold", o), line ? t(line, font, "regular", { color: gray, ...o }) : null),
    chip: (value, font = 15, o = {}) => t(value, font, "bold", { color: ground, background: accent, cornerRadius: 10, height: 36, padding: { horizontal: 8 }, ...o }),
    box: (o, ...kids) => VStack({ align: "leading", spacing: 6, padding: 12, background: well, cornerRadius: 16, ...o }, kids),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } }; };

const P = (light, dark) => ({ light, dark });
const S = system({ ground: P("#FBF8F2", "#14150F"), well: P("#EFEAE0", "#22241B"), ink: P("#101012", "#F3EEE6"), gray: P("#101012B3", "#F3EEE6B3"), accent: P("#4A5E2A", "#A9BF72"), muted: P("#1010129E", "#F3EEE68C") });
const { t, second, root, accent, muted } = S;
const DAY = 86400000, LEFT = { maxWidth: "infinity", frameAlign: "leading" }, MEDIANA = 272;
const num = v => (typeof v === "number" && isFinite(v) ? v : null);
const str = (v, n = 60) => (typeof v === "string" ? v.trim().slice(0, n) : "");
const nf = n => (n === null ? "—" : new Intl.NumberFormat("es-AR").format(Math.round(n)));
const pct = (a, b) => (a !== null && b > 0 ? Math.round((a - b) / b * 100) : null);
const sayPct = p => (p === null ? "" : (p > 0 ? "+" : p < 0 ? "−" : "") + Math.abs(p) + " %");

// el ticket: una línea punteada separa las partes, y cada renglón tiene su nombre a la izquierda y su valor a la derecha
const BAJA = P("#9A3B1E", "#F0A27E");
const rule = () => Path({ d: [["M", 0, 0.5], ["L", 1, 0.5]], stroke: muted, lineWidth: 1.5, dash: [3, 4], height: 2, maxWidth: "infinity" });
const renglon = (name, value, o = {}) => HStack({ spacing: 8, height: 20, maxWidth: "infinity" }, second(name, 15, { ...LEFT, minScale: 0.85 }), t(value, 15, "semibold", { monospacedDigit: true, width: 104, textAlign: "trailing", frameAlign: "trailing", minScale: 0.8, ...o }));
const delta = p => p === null ? second("sin semana anterior", 15, { minScale: 0.9 }) : HStack({ spacing: 6 }, t(sayPct(p), 15, "semibold", { color: p < 0 ? BAJA : accent, monospacedDigit: true, fixedSize: true }), second("vs anterior", 15, { minScale: 0.9 }));
const DIAS = ["dom", "lun", "mar", "mié", "jue", "vie", "sáb"];
const barras = (dias, h, ejes = false) => Chart({ type: "bar", data: dias.length ? dias.map(x => ({ x: x.d, y: x.v })) : DIAS.map(d => ({ x: d, y: 0 })), color: accent, barRadius: 4, xAxis: ejes, yAxis: false, axisColor: muted, highlight: -1, height: h, maxWidth: "infinity" });
const reelsChart = (reels, h) => Chart({ type: "bar", data: reels.map(r => ({ x: r.n, y: r.v })), color: accent, barRadius: 4, axisColor: muted, yAxis: false, goal: MEDIANA, highlight: -1, height: h, maxWidth: "infinity" });
// esta semana contra la anterior: 2 barras sobre la misma base
const versus = (a, b, label, w) => { const m = Math.max(a || 0, b || 0, 1), bar = (v, c) => ZStack({ align: "leading", height: 10, maxWidth: "infinity", clip: "capsule" }, Capsule({ fill: { color: muted, opacity: 0.2 } }), Capsule({ fill: c, width: Math.max(10, (v || 0) / m * w) }));
  return VStack({ align: "leading", spacing: 6, maxWidth: "infinity" }, renglon(label, nf(a)), bar(a, accent), renglon("Semana anterior", nf(b)), bar(b, muted)); };

widget = {
  layout: 2,
  initialState: { at: 0, periodo: "", seg: null, segDelta: null, views: null, prev: null, dias: [], reel: null, meta: null, metaDe: 3, reels: [] },
  refreshMinutes: 60,
  async load(ctx) {
    const d = storage.get("data", null), s = ctx.state, ok = d && typeof d === "object";
    const at = ok && typeof d.at === "string" ? Date.parse(d.at) : NaN;
    s.at = isNaN(at) ? 0 : at;
    s.periodo = ok ? str(d.periodo, 20) : "";
    s.seg = ok ? num(d.seguidores) : null;
    s.segDelta = ok ? num(d.segDelta) : null;
    s.views = ok ? num(d.views) : null;
    s.prev = ok ? num(d.viewsPrev) : null;
    s.dias = (ok && Array.isArray(d.dias) ? d.dias : []).filter(x => x && num(x.v) !== null).slice(-7).map(x => ({ d: str(x.d, 4) || "·", v: x.v }));
    const r = ok && d.reel && typeof d.reel === "object" ? d.reel : null;
    s.reel = r && num(r.views) !== null ? { n: str(r.nombre, 28) || "Reel", v: r.views, seg: num(r.seg) } : null;
    s.meta = ok ? num(d.meta) : null;
    s.metaDe = ok && num(d.metaDe) ? d.metaDe : 3;
    s.reels = (ok && Array.isArray(d.reels) ? d.reels : []).filter(x => x && num(x.v) !== null).slice(-5).map(x => ({ n: str(x.n, 6) || "·", v: x.v }));
  },
  render(ctx) {
    const s = ctx.state, f = ctx.family, p = pct(s.views, s.prev);
    const base = { ...root, align: "leading", spacing: 0 };
    const old = s.at > 0 && ctx.now - s.at > 5 * DAY;
    const label = "Views · " + (s.periodo || "7 días");
    const segTxt = s.seg === null ? "—" : nf(s.seg) + (s.segDelta ? " (" + (s.segDelta > 0 ? "+" : "−") + Math.abs(s.segDelta) + ")" : "");
    const reelTxt = s.reel ? nf(s.reel.v) + " · " + (s.reel.v / MEDIANA).toFixed(1).replace(".", ",") + "×" : "—";
    const metaTxt = s.meta === null ? "—" : s.meta + " de " + s.metaDe;
    const edad = z => (old ? HStack({ spacing: 4 }, second("Datos de", z), Text({ date: s.at, style: "relative", font: z, color: muted, lineLimit: 1 })) : second(s.at ? "Café en tu Casa" : "Esperando la mesa", z, { color: muted }));
    const heroBlock = (z = 34) => VStack({ align: "leading", spacing: 4 }, second(label, 15, { minScale: 0.85 }), t(nf(s.views), z, "bold", { contentTransition: "numericText", accentable: true }), delta(p));
    const stats = () => VStack({ spacing: 6, maxWidth: "infinity" }, renglon("Seguidores", segTxt), renglon(s.reel ? "Último reel: " + s.reel.n : "Último reel", reelTxt), renglon("Meta guardados", metaTxt, { color: accent }));
    const reelsBlock = h => VStack({ align: "leading", spacing: 4, maxWidth: "infinity" }, second("Reels · línea: mediana " + MEDIANA, 13), s.reels.length ? reelsChart(s.reels, h) : second("Sin reels todavía", 13, { height: h, ...LEFT }));

    if (f === "small") return VStack({ ...base, spacing: 4 },
      second("Views 7 días", 13), t(nf(s.views), 28, "bold", { contentTransition: "numericText", accentable: true }),
      p === null ? second("—", 13) : t(sayPct(p) + " vs anterior", 13, "semibold", { color: p < 0 ? BAJA : accent, minScale: 0.9 }),
      Spacer({ minLength: 0 }), barras(s.dias, 40, false));

    if (f === "medium") return HStack({ ...base, spacing: 16, align: "top" },
      VStack({ align: "leading", spacing: 4, width: 160, maxHeight: "infinity" }, heroBlock(34), Spacer({ minLength: 0 }), second((s.seg === null ? "—" : nf(s.seg)) + " seguidores", 13)),
      VStack({ align: "leading", spacing: 4, maxWidth: "infinity", maxHeight: "infinity" }, second("Por día, últimos 7", 13, { minScale: 0.9 }), barras(s.dias, 96)));

    const top = () => HStack({ spacing: 16, align: "top", height: 96 }, VStack({ align: "leading", spacing: 0, width: 160 }, heroBlock(34), Spacer({ minLength: 0 })), barras(s.dias, 96));
    if (f === "large") return VStack({ ...base, spacing: 10 }, top(), rule(), stats(), rule(), reelsBlock(84));
    if (f === "extraWide") return HStack({ ...base, spacing: 32, align: "top" },
      VStack({ align: "leading", spacing: 10, width: 335, maxHeight: "infinity" }, top(), rule(), stats(), Spacer({ minLength: 0 }), edad(13)),
      VStack({ align: "leading", spacing: 12, maxWidth: "infinity", maxHeight: "infinity" }, reelsBlock(150), rule(), versus(s.views, s.prev, s.periodo || "Esta semana", ctx.width - 407)));
    // extraLarge: lo de large, más esta semana contra la anterior
    return VStack({ ...base, spacing: 10 }, top(), rule(), stats(), rule(), reelsBlock(144), rule(), versus(s.views, s.prev, s.periodo || "Esta semana", ctx.width - 40), Spacer({ minLength: 0 }), edad(13));
  },
  extraWide: ctx => widget.render(ctx),
  lockScreen: {
    circular: ctx => VStack({ spacing: 0 }, Text("Views", { font: 13, color: "secondary" }), Text(ctx.state.views === null ? "—" : nf(ctx.state.views), { font: 15, weight: "semibold", lineLimit: 1, minScale: 0.6 })),
    rectangular: ctx => VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" },
      Text("Instagram", { font: 15, weight: "semibold", lineLimit: 1 }),
      Text(nf(ctx.state.views) + " views 7 días", { font: 15, lineLimit: 1, minScale: 0.6 }),
      Text((ctx.state.seg === null ? "—" : nf(ctx.state.seg)) + " seguidores", { font: 15, lineLimit: 1, minScale: 0.6 })),
    inline: ctx => Text("IG " + nf(ctx.state.views) + " views 7 días", { lineLimit: 1 }),
  },
};
