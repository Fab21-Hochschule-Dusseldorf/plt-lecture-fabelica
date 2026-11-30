// Praktikum „Modellprädiktive Regelung auf der SPS“, der Teil ohne SPS: die Strecke LIC201 im Design;
// im Ruhezustand linearisiert, der Kanal von der Ventilstellung zum Füllstand und der Knopf LinearMPC;
// der Regelkreis LIC201R mit dem Test der Übung (Sollwert 1,0 → 1,7 → 1,2 m, Ablauf 50 → 90 %) in
// Simulate, die Sprünge im Modell statt von Hand; der Regler LIC201C allein und der Dialog des Exports
// als PLCopen XML. (Den Lauf an der SPS macht mpc-sps-lauf.js.)
import { model } from "./lib.js";

export default async function (app) {
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  const shot = async (id) => {
    const m = document.querySelector("[aria-label='Graph minimap']");
    if (m) m.style.display = "none";
    await app.shot(id);
  };
  const st = await import("/src/store.ts");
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
  await model(app, "LIC201.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await shot("01-anlage");
  // linearisiert im Ruhezustand bei 13 % Ventilstellung; der Kanal, seine Sprungantwort, LinearMPC
  app.useS.setState({ panel: "linear" });
  await app.settle(600);
  await app.press("steady state");
  if (!(await until(() => S().linear.runs.length === 1, 120000))) throw new Error("not linearized");
  await app.settle(400);
  await app.press("Step");
  await app.press("LinearMPC");
  await until(() => document.body.textContent.includes("copied: paste it"), 10000);
  // (kein Einfügen im Bild: der Knopf legt den Regler nur in die Zwischenablage)
  await app.key("Escape");
  app.useS.setState({ tool: { k: "select" } });
  await app.settle(300);
  await shot("02-linear");
  const r = S().linear.runs[0];
  await app.invoke("scene_log", { message: `LIC201 ${JSON.stringify({ label: r.label, u0: r.u0, y0: r.y0, tau: r.analysis.modes.map((m) => m.tau), dc: r.analysis.channels.map((c) => c.dc_gain) })} ${document.body.textContent.match(/A LinearMPC[^.]*\./)?.[0] ?? ""}` });
  // der Regelkreis mit dem Test der Übung
  await variant("LIC201R.mo", [
    [/Fabelica\.Interfaces\.RealInput LIC201_SP\([^)]*\)/, "Fabelica.Interfaces.RealOutput LIC201_SP = if time < 60 then 1.0 elseif time < 420 then 1.7 else 1.2"],
    [/Fabelica\.Interfaces\.RealInput V202_Y\([^)]*\)/, "Fabelica.Interfaces.RealOutput V202_Y = if time < 300 then 50 else 90"],
  ]);
  app.useS.setState({ moMode: "simulate", panel: null });
  await app.settle(400);
  await app.simulate();
  if (!(await until(() => S().mo?.done, 180000))) throw new Error("Simulate did not end");
  app.useS.setState({ traces: [] });
  for (const [n, u] of [["LT201_PV", "m"], ["LIC201_SP", "m"], ["V201_Y", "%"]]) await st.addTrace(n, n, u);
  await app.settle(600);
  await shot("03-regelkreis");
  // der Regler allein, und der Dialog seines Exports
  await model(app, "LIC201C.mo");
  app.useS.setState({ moMode: "design", panel: null });
  await app.settle(600);
  await app.key(" ");
  await shot("04-regler");
  app.useS.setState({ dialog: { k: "export-code", target: "plcopen" } });
  await app.settle(300);
  await app.fill("Cycle time", "2");
  await shot("05-export");
  app.useS.setState({ dialog: null });
}
