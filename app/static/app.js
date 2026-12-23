"use strict";
const $ = (id) => document.getElementById(id);
let S, C, saved, busy = false, open = null, next = 0;

// h("div.card", {onclick: f}, child, ...) makes an element; text is only ever put in as text.
function h(what, attributes, ...children) {
  const [tag, ...names] = what.split("."), e = document.createElement(tag);
  if (names.length) e.className = names.join(" ");
  for (const [k, v] of Object.entries(attributes || {})) {
    if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
    else if (k in e && k !== "list") e[k] = v; else if (v !== false && v != null) e.setAttribute(k, v === true ? "" : v);
  }
  e.append(...children.flat().filter((c) => c != null && c !== false));
  return e;
}
async function api(name, body) {
  const r = await fetch("/themer/api/" + name, body === undefined ? {} : { method: "POST", headers: { "Content-Type": "application/json", "X-Themer-Token": S.token }, body: JSON.stringify(body) });
  const d = await r.json().catch(() => ({ error: "The server gave no answer. Try again in a moment." }));
  if (!r.ok) throw Object.assign(new Error(d.error || "Something went wrong."), { status: r.status });
  return d;
}

// ---- words
const theme = (t) => S.catalog.themes[t], bgName = (b) => S.catalog.backgrounds[b];
const kinds = (list) => { const m = new Map(); for (const b of list) if (b !== "own") { const k = S.catalog.kinds[b]; m.set(k, [...(m.get(k) || []), b]); } return [...m]; };
const lookName = (l) => !l ? "mailcow's standard look" : theme(l[0]).name + (l[1] === "own" ? "" : " with " + bgName(l[1]));
const folder = (l) => !l ? "" : l[1] === "own" ? l[0] : l[0] + "-" + l[1];
const day = (d, o) => new Date(d + "T12:00:00Z").toLocaleDateString("en-GB", { timeZone: "UTC", ...o });
const short = (d) => day(d.length === 5 ? "2024-" + d : d, d.length === 5 ? { day: "numeric", month: "long" } : { day: "numeric", month: "long", year: "numeric" });
const eventName = (id) => id === null ? "Everyday" : C.events.find((e) => e.id === id)?.name || "Everyday";
function when(e) {
  if (e.type === "easter") return `Every year, from ${e.before} days before Easter Sunday to ${e.after} ${e.after === 1 ? "day" : "days"} after`;
  const range = e.from === e.to ? short(e.from || "01-01") : `${e.from ? short(e.from) : "?"} to ${e.to ? short(e.to) : "?"}`;
  return (e.type === "yearly" ? "Every year, " : "Once, ") + range;
}
function showName(s) {
  if (s.kind === "standard") return "mailcow's standard look";
  if (s.kind === "group") return `Random from ${C.groups.find((g) => g.id === s.group)?.name || "a group that is gone"}`;
  return theme(s.theme).name + (theme(s.theme).backgrounds.length < 2 || s.background === "own" ? "" : s.background === "any" ? ", any background you like" : " with " + bgName(s.background));
}

// ---- changes
let timer, asked = 0;
function changed(redraw = true) {
  $("bar").hidden = JSON.stringify(C) === saved; $("bar-text").textContent = "You have changes that are not saved.";
  if (redraw) draw();
  clearTimeout(timer);
  const mine = ++asked;
  timer = setTimeout(async () => { try { const f = await api("forecast", C); if (mine === asked) { Object.assign(S, f); drawNow(); } } catch {} }, 350);
}
function use(state) { clearTimeout(timer); asked++; S = state; C = structuredClone(S.config); if (Array.isArray(C.backgrounds)) C.backgrounds = {}; saved = JSON.stringify(C); $("bar").hidden = true; draw(); }

// ---- pieces
const select = (value, options, onpick, extra) => { const s = h("select", { onchange: () => onpick(s.value), ...extra }, options.map(([v, t]) => h("option", { value: v }, t))); s.value = value; return s; };
const field = (label, control) => h("label.field", null, label, control);
const check = (on, label, onpick, cls = "check") => h("label." + cls, null, h("input", { type: "checkbox", checked: on, onchange: (e) => onpick(e.target.checked) }), label);
const themes = () => Object.keys(S.catalog.themes);
function paint(box, colours) { for (const c of colours) { const i = h("i"); i.style.background = c; box.append(i); } return box; }
const swatch = (t) => paint(h("div.swatch", { ariaHidden: "true" }), [...theme(t).light.slice(0, 3), ...theme(t).dark.slice(0, 3)]);
function picker(s, set) {
  const first = s.kind === "group" ? "g:" + s.group : s.kind === "theme" ? "t:" + s.theme : "standard";
  const what = select(first, [], (v) => set(v === "standard" ? { kind: "standard" } : v[0] === "g" ? { kind: "group", group: v.slice(2) } : { kind: "theme", theme: v.slice(2), background: "any" }));
  what.append(h("option", { value: "standard" }, "mailcow's standard look"), h("optgroup", { label: "Random from a group" }, C.groups.map((g) => h("option", { value: "g:" + g.id }, g.name))), h("optgroup", { label: "One theme" }, themes().map((t) => h("option", { value: "t:" + t }, theme(t).name))));
  what.value = first;
  const b = s.kind === "theme" ? theme(s.theme).backgrounds : [];
  return [field("Show", what), b.length > 1 && field("Sign-in background", bgSelect(s.background, s.theme, true, (v) => set({ ...s, background: v }))),
    s.kind === "theme" && h("button.btn.plain", { type: "button", onclick: () => preview([s.theme, s.background === "any" ? "own" : s.background]) }, "Preview")];
}

// The backgrounds of one theme as a list, sorted by kind.
function bgSelect(value, t, any, onpick) {
  const s = select(value, any ? [["any", "Any that I like"], ["own", bgName("own")]] : [["own", bgName("own")]], onpick);
  s.append(...kinds(theme(t).backgrounds).map(([k, l]) => h("optgroup", { label: k }, l.map((b) => h("option", { value: b }, bgName(b)))))); s.value = value; return s;
}
const unfolded = new Set();
function liking(t) {
  const c = theme(t), liked = C.backgrounds[t] || c.backgrounds;
  const put = (want) => { const l = c.backgrounds.filter(want); if (l.join() === c.backgrounds.join()) delete C.backgrounds[t]; else C.backgrounds[t] = l; changed(); };
  const chip = (b, label) => check(liked.includes(b), label, (v) => put((x) => x === b ? v : liked.includes(x)), "chip");
  return h("details", { open: unfolded.has(t), ontoggle: (e) => { if (e.target.open) unfolded.add(t); else unfolded.delete(t); } }, h("summary", null, `Sign-in backgrounds: ${liked.length} of ${c.backgrounds.length} ticked`),
    h("div.chips", null, chip("own", c.moves ? "Its own, moving" : "Its own, still")),
    kinds(c.backgrounds).map(([k, l]) => { const all = l.every((b) => liked.includes(b)); return h("fieldset.chips", null, h("legend", null, k), l.map((b) => chip(b, bgName(b))),
      h("button.link", { type: "button", ariaLabel: `${all ? "Untick" : "Tick"} all of ${k}`, onclick: () => put((x) => l.includes(x) ? !all : liked.includes(x)) }, all ? "Untick all" : "Tick all")); }));
}

// ---- a sign-in page in a frame, drawn at full size and scaled down
function frame(stage, look, dark) {
  const f = h("iframe", { title: "Preview of the sign-in page", tabIndex: -1, src: `/themer/preview?look=${folder(look)}&dark=${dark ? 1 : 0}` });
  const fit = () => { const w = stage.clientWidth, t = stage.clientHeight; if (!w) return; const z = Math.min(1, Math.max(w / 1280, t / 900)); f.style.width = w / z + "px"; f.style.height = t / z + "px"; f.style.transform = `scale(${z})`; };
  stage.replaceChildren(f); new ResizeObserver(fit).observe(stage); fit();
}
const isDark = () => { const t = document.documentElement.dataset.theme; return t ? t === "dark" : matchMedia("(prefers-color-scheme: dark)").matches; };
function preview(look, dark = isDark()) {
  const go = (l, d) => { preview(l, d); };
  const t = look[0];
  $("preview-tools").replaceChildren(field("Theme", select(t, themes().map((x) => [x, theme(x).name]), (x) => go([x, theme(x).backgrounds.includes(look[1]) ? look[1] : "own"], dark))),
    ...(theme(t).backgrounds.length > 1 ? [field("Sign-in background", bgSelect(look[1], t, false, (b) => go([t, b], dark)))] : []),
    field("Mode", select(dark ? "1" : "0", [["0", "Light"], ["1", "Dark"]], (v) => go(look, v === "1"))));
  if (!$("preview").open) $("preview").showModal();
  frame($("stage"), look, dark);
}

// ---- the page
let shown = "";
function drawNow() {
  const n = S.now, box = $("now-text"); if (!box) return;
  const why = S.override ? "Chosen in mailcow's own theme list" : n.event === null ? "Your everyday look" : `Because of ${eventName(n.event)} in your calendar`;
  box.replaceChildren(...[h("p.muted", null, "Showing now"), h("p.big", null, S.override ? S.override : cap(lookName(n.look))), h("p", null, why), S.override && h("p.muted", null, `The picture shows what Themer would use: ${lookName(n.look)}.`), h("p.muted", null, `It is ${n.time.slice(11)} in ${C.timezone.replaceAll("_", " ")}.`)].filter(Boolean));
  if (!$("bar").hidden) box.append(h("p.muted", null, "This is with your changes, which are not saved yet."));
  const key = folder(n.look) + isDark();
  if (key !== shown || !$("now-stage").firstChild) { shown = key; frame($("now-stage"), n.look, isDark()); }
  $("days").replaceChildren(...S.days.map((d, i) => h("li", null, h("button", { type: "button", disabled: !d.look, onclick: () => preview(d.look) },
    d.look ? paint(h("span.sw", { ariaHidden: "true" }), [theme(d.look[0]).light[0], theme(d.look[0]).light[2], theme(d.look[0]).dark[1]]) : null, h("b", null, i === 0 ? "Today" : i === 1 ? "Tomorrow" : day(d.day, { weekday: "short", day: "numeric", month: "short" })), h("span", null, d.look ? theme(d.look[0]).name : "Standard"), h("span.muted", null, d.look && d.look[1] !== "own" ? bgName(d.look[1]) : eventName(d.event))))));
  $("year").replaceChildren(...(S.periods.length < 2 ? [h("li", null, h("p.muted", null, C.calendar ? "No date in your calendar comes up in the next year." : "The calendar is off, so the everyday look is used all year."))] : S.periods.map((p) => h("li", null, h("div.row.mid", null, h("div.what", null, h("b", null, eventName(p.event)), h("span.muted", null, showName(p.event === null ? C.everyday : C.events.find((e) => e.id === p.event)?.show || C.everyday))), h("span.muted", null, `${short(p.from)} to ${short(p.to)}`))))));
}
const cap = (s) => s[0].toUpperCase() + s.slice(1);
const newId = () => { let i; do i = "n" + Date.now().toString(36) + (next++).toString(36); while ([...C.events, ...C.groups].some((x) => x.id === i)); return i; };

function eventRow(e) {
  const isOpen = open === e.id, set = (k, v) => { e[k] = v; changed(); };
  const text = (label, k, attributes) => field(label, h("input", { value: e[k] ?? "", oninput: (x) => { e[k] = x.target.value; changed(false); }, ...attributes }));
  // A yearly date has no year; the field shows it in a leap year and the year is thrown away.
  const date = (label, k) => e.type === "once" ? field(label, h("input", { type: "date", value: e[k] || "", onchange: (x) => set(k, x.target.value) }))
    : field(label, h("span.row", null, select((e[k] || "01-01").slice(3), Array.from({ length: 31 }, (_, i) => [String(i + 1).padStart(2, "0"), i + 1]), (v) => set(k, (e[k] || "01-01").slice(0, 3) + v), { ariaLabel: label + ", day" }), select((e[k] || "01-01").slice(0, 2), Array.from({ length: 12 }, (_, i) => { const m = String(i + 1).padStart(2, "0"); return [m, day(`2024-${m}-01`, { month: "long" })]; }), (v) => set(k, v + (e[k] || "01-01").slice(2)), { ariaLabel: label + ", month" })));
  return h("li" + (e.on ? "" : ".off"), null, h("div.row.mid", null, h("input", { type: "checkbox", checked: e.on, ariaLabel: `Use ${e.name}`, onchange: (x) => set("on", x.target.checked) }),
    h("div.what", null, h("b", null, e.name || "New date"), h("span.muted", null, when(e)), h("span.muted", null, showName(e.show))),
    h("button.btn.plain", { type: "button", ariaExpanded: String(isOpen), onclick: () => { open = isOpen ? null : e.id; draw(); } }, isOpen ? "Done" : "Edit")),
    isOpen && h("div.edit", null, h("div.row", null, text("Name", "name", { maxLength: 60 }), field("Comes back", select(e.type, [["yearly", "Every year"], ["easter", "Around Easter"], ["once", "Once"]], (v) => { e.type = v; delete e.from; delete e.to; delete e.before; delete e.after; if (v === "easter") { e.before = 3; e.after = 1; } else { const t = S.now.time.slice(0, 10); e.from = e.to = v === "once" ? t : t.slice(5); } changed(); })),
      e.type === "easter" ? [["Days before Easter Sunday", "before"], ["Days after", "after"]].map(([l, k]) => field(l, h("input", { type: "number", min: 0, max: 60, value: e[k], onchange: (x) => set(k, Math.max(0, Math.min(60, Math.round(+x.target.value) || 0))) }))) : [date("First day", "from"), date("Last day", "to")]),
      h("div.row", null, picker(e.show, (s) => set("show", s)), h("button.btn.bad.push", { type: "button", onclick: () => { C.events = C.events.filter((x) => x !== e); changed(); } }, "Delete"))));
}
function draw() {
  const y = scrollY, focus = document.activeElement?.dataset?.f; shown = "";
  const used = (g) => C.everyday.group === g.id || C.events.some((e) => e.show.group === g.id);
  $("main").replaceChildren(
    h("section", { id: "now" }, h("h1", null, "How mailcow looks"),
      S.override && h("div.note", null, h("p", null, h("b", null, "mailcow's own theme list decides right now. "), `"${S.override}" is chosen there, and that goes before Themer.`), h("button.btn.main", { type: "button", onclick: takeover }, "Let Themer decide")),
      h("div.cols.now", null, h("div.card", null, h("div.stage", { id: "now-stage" })), h("div.card", null, h("div", { id: "now-text" }), h("h2", null, "Everyday"), h("p.muted", null, "Used on every day without a date in the calendar."), h("div.row", null, picker(C.everyday, (s) => { C.everyday = s; changed(); })),
        h("div.row", null, field("Random choices change", select(C.every, [["day", "Every day"], ["hour", "Every hour"], ["week", "Every Monday"], ["visitor", "For each visitor, every day"]], (v) => { C.every = v; changed(); })), field("Time zone", select(C.timezone, S.zones.map((z) => [z, z.replaceAll("_", " ")]), (v) => { C.timezone = v; changed(); }))))),
      h("h2", null, "The next two weeks"), C.every === "visitor" && h("p.muted", null, "Every visitor gets a choice of their own; these are examples."), C.every === "hour" && h("p.muted", null, "This is how it looks at noon; it changes every hour."), h("ul.days", { id: "days" })),
    h("section", { id: "calendar" }, h("h2", null, "Calendar"), h("div.card", null, check(C.calendar, h("span", null, h("b", null, "Follow the calendar"), h("span.muted", null, " (when off, the everyday look is always used)")), (v) => { C.calendar = v; changed(); }),
      h("p.muted", null, "When dates overlap, the shortest one counts. Christmas goes before winter."), h("ul.list", null, C.events.map(eventRow)),
      h("div", null, h("button.btn", { type: "button", onclick: () => { const t = S.now.time.slice(5, 10), e = { id: newId(), name: "New date", on: true, type: "yearly", from: t, to: t, show: { kind: "theme", theme: "fold", background: "any" } }; C.events.push(e); open = e.id; changed(); } }, "Add a date"))),
      h("div.card", null, h("h3", null, "The year ahead"), h("ul.list", { id: "year" }))),
    h("section", { id: "groups" }, h("h2", null, "Groups"), h("p.muted", null, "A random choice goes through every theme of its group before one comes back."), h("div.grid", null, C.groups.map((g) => h("div.card", null, field("Name", h("input", { value: g.name, maxLength: 60, oninput: (e) => { g.name = e.target.value; changed(false); }, onchange: () => changed() })),
      h("fieldset.chips", null, h("legend", null, "Themes"), themes().map((t) => check(g.themes.includes(t), theme(t).name, (v) => { g.themes = themes().filter((x) => x === t ? v : g.themes.includes(x)); changed(); }, "chip"))),
      h("div", null, h("button.btn.bad", { type: "button", disabled: used(g), title: used(g) ? "The everyday look or a date uses this group" : "", onclick: () => { C.groups = C.groups.filter((x) => x !== g); changed(); } }, used(g) ? "In use" : "Delete group"))))),
      h("div", null, h("button.btn", { type: "button", onclick: () => { C.groups.push({ id: newId(), name: "New group", themes: ["fold"] }); changed(); } }, "Add a group"))),
    h("section", { id: "themes" }, h("h2", null, "Themes and backgrounds you like"), h("p.muted", null, "Random choices only use the backgrounds you tick here. All of them stand still for people who asked their device for less motion."), h("div.grid", null, themes().map((t) => { const c = theme(t), liked = C.backgrounds[t] || c.backgrounds; return h("div.card", null, swatch(t), h("div.row.mid", null, h("h3", null, c.name), h("button.btn.plain.push", { type: "button", ariaLabel: "Preview " + c.name, onclick: () => preview([t, liked[0]]) }, "Preview")), h("p.muted", null, c.about + "."),
      c.backgrounds.length > 1 ? liking(t) : h("p.muted", null, "Comes with one moving scene, by day and by night.")); }))));
  let i = 0; for (const e of $("main").querySelectorAll("button,input,select")) e.dataset.f = i++;
  drawNow(); scrollTo(0, y); if (focus !== undefined) $("main").querySelector(`[data-f="${focus}"]`)?.focus({ preventScroll: true });
}
async function send(name, body) {
  if (busy) return; busy = true; $("save").disabled = true;
  try { use(await api(name, body)); }
  catch (e) { $("bar").hidden = false; $("bar-text").textContent = e.message; }
  busy = false; $("save").disabled = false;
}
const takeover = () => { if ($("bar").hidden || confirm("Your changes are not saved and will be lost. Go on?")) send("takeover", {}); };
$("save").onclick = () => send("save", C);
$("undo").onclick = () => { api("state").then(use).catch((e) => { $("bar-text").textContent = e.message; }); };
$("preview-close").onclick = () => $("preview").close();
$("preview").onclose = () => $("stage").replaceChildren();
addEventListener("beforeunload", (e) => { if (!$("bar").hidden) e.preventDefault(); });
api("state").then(use).catch((e) => { if (e.status === 401) location.href = "/admin"; else $("main").replaceChildren(h("p", null, e.message)); });
