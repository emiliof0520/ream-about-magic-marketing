// Content calendar: what to post today, then the next posts. The data comes from the feed (data.json), updated in chat.
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o });
  return { ground, well, ink, gray, accent, muted, t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    round: (icon, label, action, args, o = {}) => Button({ action, args }, Icon(icon, { label, font: 17, color: gray, width: 32, height: 32, ...o })),
    pair: (title, line, font = 15, o = {}) => VStack({ align: "leading", spacing: font > 13 ? 6 : 4, maxWidth: "infinity", frameAlign: "leading" }, t(title, font, "semibold", o), line ? t(line, font, "regular", { color: gray, ...o }) : null),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } }; };
const midnights = (now, n = 3) => Array.from({ length: n }, (_, i) => { const d = new Date(now); return { at: new Date(d.getFullYear(), d.getMonth(), d.getDate() + i + 1).getTime() + 1000, state: {} }; });
const DAY = 86400000;
const dayAt = (year, month, day) => Date.UTC(year, month - 1, day) / DAY;
const FORMATS = new Map(), formatOf = (locale, options) => { const key = locale + JSON.stringify(options); if (!FORMATS.has(key)) FORMATS.set(key, new Intl.DateTimeFormat(locale, options)); return FORMATS.get(key); };
const dayOf = (when, zone) => {
  if (typeof when === "string" && /^\d{4}-\d{2}-\d{2}([T ][\d:.]+)?$/.test(when)) return dayAt(+when.slice(0, 4), +when.slice(5, 7), +when.slice(8, 10));
  if (typeof when === "number" && Math.abs(when) < 1e7) return when;
  const date = new Date(typeof when === "number" && when >= 1e9 && when < 4e9 ? when * 1000 : when ?? NaN), p = {};
  if (isNaN(date)) return NaN;
  for (const { type, value } of formatOf("en-US", { timeZone: zone, year: "numeric", month: "numeric", day: "numeric" }).formatToParts(date)) p[type] = +value;
  return dayAt(p.year, p.month, p.day);
};
const sayDay = (day, locale, options = { weekday: "short", month: "short", day: "numeric" }) => formatOf(locale, { ...options, timeZone: "UTC" }).format(new Date(day * DAY));

const P = (light, dark) => ({ light, dark }), LEFT = { maxWidth: "infinity", frameAlign: "leading" };
const PINK = P("#F7A8C8", "#F07BB0"), PLUM = "#2A1A22", ROSE = P("#B8336F", "#F7A8C8"), INK = P("#2A1A22", "#F6F0E4");
const { t, second, pair, round, well, gray, root: base } = system({ ground: P("#F6F0E4", "#2A1A22"), well: P("#ECE0CC", "#3D2731"), ink: INK, gray: P("#2A1A22B3", "#F6F0E4B8"), accent: ROSE, muted: P("#2A1A229E", "#F6F0E49E") });
const CAL = "https://claude.ai/artifact/GugshxKcr18ognbakf3qwA";
const WORD = { posted: "Posted", ready: "Ready", you: "Needs you", making: "Making", open: "Open" };

widget = {
  layout: 2,
  initialState: { posts: [], link: null },
  refreshMinutes: 720,
  async load(ctx) {
    const d = storage.get("data", null);
    if (d && Array.isArray(d.posts)) { ctx.state.posts = d.posts.filter(p => p && p.date && p.title); ctx.state.link = typeof d.link === "string" ? d.link : null; }
  },
  timeline(ctx) { return midnights(ctx.now); },
  actions: { async refresh(ctx) { await widget.load(ctx); } },
  render(ctx) { return view(ctx); },
  extraWide: ctx => widget.render(ctx),
  leftOut: { small: ["refresh"] },
  lockScreen: {
    circular: ctx => { const { left } = plan(ctx); return VStack({ spacing: 0 }, Icon("calendar", { font: 17, label: "Posts this week" }), Text(String(left), { font: 20, weight: "bold", lineLimit: 1, minScale: 0.6 }), Text("to post", { font: 11, color: "secondary", lineLimit: 1 })); },
    rectangular: ctx => { const { lead, today } = plan(ctx); return VStack({ align: "leading", spacing: 0, ...LEFT },
      Text(lead ? (lead.day === today ? "Post today" : "Next · " + sayDay(lead.day, ctx.locale, { weekday: "short", day: "numeric" })) : "Calendar", { font: 15, weight: "semibold", lineLimit: 1 }),
      Text(lead ? lead.short || lead.title : "All caught up", { font: 15, lineLimit: 1, minScale: 0.6 }),
      Text(lead ? WORD[lead.status] || "Open" : "Nothing planned", { font: 15, color: "secondary", lineLimit: 1 })); },
    inline: ctx => { const { lead, today } = plan(ctx); return Text(lead ? (lead.day === today ? "Today: " : sayDay(lead.day, ctx.locale, { weekday: "short" }) + ": ") + (lead.short || lead.title) : "No posts planned", { lineLimit: 1, minScale: 0.6 }); },
  },
};

// Today's post (or the next one) leads; then all posts from today on, in date order.
function plan(ctx) {
  const today = dayOf(ctx.now, ctx.timeZone);
  const all = (ctx.state.posts || []).map(p => ({ ...p, day: dayOf(p.date) })).filter(p => p.day >= today).sort((a, b) => a.day - b.day);
  const lead = all.find(p => p.day === today && p.status !== "posted") || all.find(p => p.day === today) || all.find(p => p.status !== "posted") || null;
  const week = all.filter(p => p.day < today + 7 && p.status !== "posted");
  return { today, all, lead, left: week.length, week };
}

function view(ctx) {
  const f = ctx.family, W = ctx.width, H = ctx.height, { today, all, lead, week } = plan(ctx), link = ctx.state.link || CAL;
  const root = { ...base, design: "rounded", spacing: 0, align: "leading" };
  const dd = day => (day === today ? "Today" : sayDay(day, ctx.locale, { weekday: "short" })), nn = day => sayDay(day, ctx.locale, { day: "numeric" });
  const isToday = p => p.day === today, posts = lead ? [lead, ...all.filter(p => p !== lead)].slice(0, 10) : [];
  const line = p => (WORD[p.status] || "Open") + " · " + p.where;
  const toGo = week.length + (week.length === 1 ? " post" : " posts") + " to go";
  // The motif: a ticket stub. The date sits on the stub, peach for today, plum for the days after.
  const stub = (p, font) => font > 13
    ? VStack({ spacing: 8, width: 72, height: 52, background: isToday(p) ? PINK : well, cornerRadius: 10 }, t(dd(p.day), 15, "semibold", { color: isToday(p) ? PLUM : gray }), t(nn(p.day), 15, "bold", { color: isToday(p) ? PLUM : INK }))
    : t(isToday(p) ? "Today" : dd(p.day) + " " + nn(p.day), 13, "semibold", { color: isToday(p) ? PLUM : INK, width: 64, height: 28, background: isToday(p) ? PINK : well, cornerRadius: 14 });
  const row = (p, h) => Link(link, HStack({ spacing: 12, height: h, maxWidth: "infinity" }, stub(p, 13), VStack({ align: "leading", spacing: 4, ...LEFT }, t(p.short || p.title, 13, "semibold"), HStack({ spacing: 0 }, t(WORD[p.status] || "Open", 13, "semibold", { color: p.status === "you" ? ROSE : gray, fixedSize: true }), second(" · " + p.where, 13)))));
  const list = (title, font, rh) => ZStack({ align: "topTrailing", ...FULL },
    List({ id: "posts", spacing: 0 }, Header({ height: 32, padding: { trailing: 36 } }, t(title, font, "bold", { ...LEFT, minScale: 0.8, color: ROSE })), posts.map(p => row(p, rh))),
    round("arrow-clockwise", "Refresh", "refresh", {}, { frameAlign: "trailing" }));
  if (!lead) return VStack({ ...root, spacing: 6, justify: "center" }, Icon("calendar-check", { font: 28, style: "duotone", color: INK, fill: PINK, label: "Calendar" }), t("All caught up", 15, "semibold"), second("Ask Claude for the next plan", 13, { lineLimit: 2 }), Spacer());
  if (f === "small") {   // 1 post a page: today first
    const card = p => VStack({ align: "leading", spacing: 4, height: H - 76, maxWidth: "infinity", frameAlign: "topLeading" },
      t(isToday(p) ? "Today" : dd(p.day) + " " + nn(p.day), 13, "semibold", { color: isToday(p) ? ROSE : gray }),
      t(p.short || p.title, 15, "bold", { lineLimit: 3, accentable: true, maxWidth: "infinity", frameAlign: "leading" }), Spacer({ minLength: 0 }), t(WORD[p.status] || "Open", 13, "semibold", { color: p.status === "you" ? ROSE : gray }));
    return VStack(root, List({ id: "posts", spacing: 0 }, Header({ height: 32 }, t("To post", 15, "bold", { ...LEFT, color: ROSE })), posts.map(card)));
  }
  if (f === "medium") return VStack(root, list(toGo, 13, (H - 72) / 2));
  const counts = ["ready", "you", "making"].map(s => [s, all.filter(p => p.status === s).length]);
  const tiles = HStack({ spacing: 8, height: 76, maxWidth: "infinity", margin: { horizontal: -4 } }, counts.map(([s, n]) =>
    VStack({ align: "leading", spacing: 2, padding: 12, background: well, cornerRadius: 12, ...FULL }, t(String(n), 28, "bold", { color: s === "you" ? ROSE : INK, contentTransition: "numericText" }), second(WORD[s], 13))));
  const pitch = room => room / Math.max(1, Math.floor(room / 48));
  if (f === "extraWide") {
    const col = (W - 40 - 32) / 2;
    return HStack({ ...root, spacing: 32, align: "top" },
      VStack({ align: "leading", spacing: 8, width: col, maxHeight: "infinity", frameAlign: "top" }, t("Content calendar", 17, "semibold", { height: 32 }), second("Coming up, by status", 13), tiles, Spacer()),
      VStack({ width: col, maxHeight: "infinity" }, list(toGo, 17, pitch(H - 40 - 36))));
  }
  if (f === "extraLarge") return VStack({ ...root, spacing: 16 }, VStack({ align: "leading", spacing: 8 }, t("Coming up, by status", 15, "regular", { color: gray }), tiles), list(toGo, 17, pitch(H - 40 - 36 - 120)));
  return VStack(root, list(toGo, 17, pitch(H - 40 - 36)));
}
