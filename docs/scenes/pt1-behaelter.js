// Übung „PT1-Glied am Behälter“: L101 im Design; ein kleiner Sprung des Zulaufs (2,727 auf
// 3,0 kg/s bei 100 s) in Simulate, der Sprung im Modell statt von Hand (die Echtzeit hängt die
// Entwicklungsversion bei langen Läufen auf); dann im Ruhezustand linearisiert bei drei Zuläufen
// (Füllstand 1 m, 0,25 m und 1,5 m): Bode übereinander, Sprungantworten, Modes.
import { model } from "./lib.js";

export default async function (app) {
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  // (die Übersichtskarte unten rechts verdeckt sonst einen Teil des Diagramms)
  const shot = async (id) => {
    const m = document.querySelector("[aria-label='Graph minimap']");
    if (m) m.style.display = "none";
    await app.shot(id);
  };
  const channel = (has) => {
    const sel = document.querySelector("select[aria-label='Channel']"), o = [...sel.options].find((x) => x.text.includes(has));
    if (!o) throw new Error(`no channel ${has}: ${[...sel.options].map((x) => x.text)}`);
    sel.value = o.value;
    sel.dispatchEvent(new Event("change", { bubbles: true }));
  };
  const st = await import("/src/store.ts");
  // (das Modell, sein Text nach `reps` geändert, unter seinem Namen geöffnet)
  const variant = async (name, reps) => {
    const path = decodeURIComponent(new URL(`../models/${name}`, import.meta.url).pathname).replace(/^\/@fs/, "");
    const [items] = await app.invoke("open_asc", { path });
    let text = await app.invoke("mo_text", { items });
    for (const [a, b] of reps) {
      if (!a.test(text)) throw new Error(`variant ${name}: ${a}`);
      text = text.replace(a, b);
    }
    await app.load(await app.invoke("mo_parse", { text }), name);
  };
  const inflow = (q) => S().items.map((it) => (it.t === "sym" && it.attrs.InstName === "FZU101" ? { ...it, attrs: { ...it.attrs, Modifiers: it.attrs.Modifiers.replace(/start = [\d.]+/, `start = ${q}`) } } : it));
  await model(app, "L101.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await shot("01-anlage");
  await variant("L101.mo", [[/Fabelica\.Interfaces\.RealInput FZU101\([^)]*\)/, "Fabelica.Interfaces.RealOutput FZU101(unit = \"kg/s\") = if time < 100 then 2.727 else 3.0"], [/StopTime = [\d.e+]+/, "StopTime = 4000"]]);
  app.useS.setState({ moMode: "simulate", panel: null });
  await app.settle(400);
  await app.simulate();
  if (!(await until(() => S().mo?.done, 120000))) throw new Error("Simulate did not end");
  await app.settle(600);
  await shot("02-sprung");
  // (im Ruhezustand linearisiert, je Zulauf ein Arbeitspunkt, ohne Lauf: vom Start aus gesucht)
  await model(app, "L101.mo");
  app.useS.setState({ moMode: "design", panel: "linear" });
  await app.settle(600);
  const qs = [2.727, 1.3635, 3.34]; // (der erste: 1 m, ihn zeigt Modes)
  for (let i = 0; i < qs.length; i++) {
    app.useS.setState({ items: inflow(qs[i]) });
    await app.settle(300);
    await app.press("steady state");
    if (!(await until(() => S().linear.runs.length === i + 1, 120000))) throw new Error(`not linearized at ${qs[i]}`);
  }
  await app.settle(400);
  await shot("03-bode");
  await app.press("Step");
  await shot("04-sprung-linear");
  await app.press("Modes");
  await shot("05-modes");
  const runs = S().linear.runs.map((r) => ({ label: r.label, tau: r.analysis.modes.map((m) => m.tau), dc: r.analysis.channels.map((c) => c.dc_gain) }));
  await app.invoke("scene_log", { message: `L101 ${JSON.stringify(runs)}` });
}
