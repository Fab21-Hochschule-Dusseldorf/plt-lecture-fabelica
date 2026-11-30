// Übung „Sensordynamik“: T102 im Design; der Sollwertsprung auf 45 °C (20 s) in Simulate mit dem
// Regler, der den Fühler nicht kennt (k = 5 kW/K, Ti = 20 s): wahre Temperatur und Messwert
// schwingen; im Ruhezustand linearisiert, dann mit k = 2,2 kW/K, Ti = 50 s noch einmal: Bode
// übereinander; zuletzt der Sprungversuch: der Eingang des Fühlers springt bei 30 s auf 50 °C. Die
// Sprünge im Modell statt von Hand (die Echtzeit hängt die Entwicklungsversion bei langen Läufen auf).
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
  const run = async (id) => {
    app.useS.setState({ moMode: "simulate", panel: null });
    await app.settle(400);
    await app.simulate();
    if (!(await until(() => S().mo?.done, 120000))) throw new Error("Simulate did not end");
    await app.settle(600);
    await shot(id);
  };
  await model(app, "T102.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await shot("01-anlage");
  await variant("T102.mo", [[/Fabelica\.Interfaces\.RealInput TIC102_SP\([^)]*\)/, "Fabelica.Interfaces.RealOutput TIC102_SP(unit = \"degC\") = if time < 20 then 40 else 45"]]);
  await run("02-schwingung");
  await model(app, "T102.mo");
  app.useS.setState({ moMode: "design", panel: "linear" });
  await app.settle(600);
  await app.press("steady state");
  if (!(await until(() => S().linear.runs.length === 1, 120000))) throw new Error("not linearized");
  app.useS.setState({ items: S().items.map((it) => (it.t === "sym" && it.attrs.InstName === "tic102" ? { ...it, attrs: { ...it.attrs, Modifiers: it.attrs.Modifiers.replace("k = 5, Ti = 20", "k = 2.2, Ti = 50") } } : it)) });
  await app.settle(300);
  await app.press("steady state");
  if (!(await until(() => S().linear.runs.length === 2, 120000))) throw new Error("not linearized again");
  channel("(L) → tic102.y (L)");
  await app.settle(400);
  await shot("03-bode");
  const m = S().linear.runs.map((r) => ({ label: r.label, margins: r.analysis.channels.find((c) => c.margins)?.margins }));
  await app.invoke("scene_log", { message: `T102 ${JSON.stringify(m)}` });
  // (der Sprungversuch: ein Sprung von 40 auf 50 °C an den Eingang des Fühlers statt des Anzeigers)
  await variant("T102.mo", [
    [/connect\(ti102\.PV, tt102a\.u\)/, "connect(bath.y, tt102a.u)"],
    [/equation/, 'Modelica.Blocks.Sources.Step bath(height = 10, offset = 40, startTime = 30) "Bad: 40, ab 30 s 50 degC" annotation(Placement(transformation(origin = {-22, 74}, extent = {{-4, -4}, {4, 4}})));\nequation'],
    [/StopTime = [\d.e+]+/, "StopTime = 360"],
  ]);
  await run("04-sprungtest");
}
