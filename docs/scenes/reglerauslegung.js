// Übung „Reglerauslegung“: L102 im Design; mit der Starteinstellung (k = 50 %/m, Ti = 500 s)
// Sollwertsprung auf 1,2 m (60 s) und Störung (Ablaufventil 70 %, 1000 s) in Simulate, die Sprünge
// im Modell statt von Hand (die Echtzeit hängt die Entwicklungsversion bei langen Läufen auf);
// im Ruhezustand linearisiert, dann mit k = 500 %/m, Ti = 200 s noch einmal: Bode übereinander,
// Matrizen; zuletzt die Lösung L102R mit Vorfilter und Vorsteuerung im Design.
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
  await model(app, "L102.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await shot("01-anlage");
  await variant("L102.mo", [
    [/Fabelica\.Interfaces\.RealInput LIC102_SP\([^)]*\)/, "Fabelica.Interfaces.RealOutput LIC102_SP(unit = \"m\") = if time < 60 then 1 else 1.2"],
    [/Fabelica\.Interfaces\.RealInput V102_Y\([^)]*\)/, "Fabelica.Interfaces.RealOutput V102_Y(unit = \"%\") = if time < 1000 then 50 else 70"],
    [/StopTime = [\d.e+]+/, "StopTime = 1600"],
  ]);
  app.useS.setState({ moMode: "simulate", panel: null });
  await app.settle(400);
  await app.simulate();
  if (!(await until(() => S().mo?.done, 120000))) throw new Error("Simulate did not end");
  await app.settle(600);
  await shot("02-ausgangslage");
  // (linearisiert im Ruhezustand, vom Start aus: Starteinstellung, dann k = 500 %/m, Ti = 200 s)
  await model(app, "L102.mo");
  app.useS.setState({ moMode: "design", panel: "linear" });
  await app.settle(600);
  await app.press("steady state");
  if (!(await until(() => S().linear.runs.length === 1, 120000))) throw new Error("not linearized");
  app.useS.setState({ items: S().items.map((it) => (it.t === "sym" && it.attrs.InstName === "lic102" ? { ...it, attrs: { ...it.attrs, Modifiers: it.attrs.Modifiers.replace("k = 50, Ti = 500", "k = 500, Ti = 200") } } : it)) });
  await app.settle(300);
  await app.press("steady state");
  if (!(await until(() => S().linear.runs.length === 2, 120000))) throw new Error("not linearized again");
  channel("(L) → lic102.y (L)");
  await app.settle(400);
  await shot("03-bode");
  await app.press("Matrices");
  await shot("04-matrizen");
  const m = S().linear.runs.map((r) => ({ label: r.label, margins: r.analysis.channels.find((c) => c.margins)?.margins, outputs: r.lin.outputs }));
  await app.invoke("scene_log", { message: `L102 ${JSON.stringify(m)}` });
  await model(app, "L102R.mo");
  app.useS.setState({ moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await shot("05-vorsteuerung");
}
