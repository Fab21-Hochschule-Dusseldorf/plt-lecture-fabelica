// Übung „Störgrößenaufschaltung“: R301 im Design; in Echtzeit eingeschwungen, linearisiert am Zustand
// des Laufs (Modes, Pole und Nullstellen des Kanals Außentemperatur → Reaktortemperatur); R301R im
// Design; in Echtzeit zweimal derselbe Sprung der Außentemperatur, ohne und mit Aufschaltung; der
// geschlossene Kreis linearisiert, ohne und mit Aufschaltung, im Bode-Diagramm übereinander.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  const channel = (has) => {
    const sel = document.querySelector("select[aria-label='Channel']"), o = [...sel.options].find((x) => x.text.includes(has));
    if (!o) throw new Error(`no channel ${has}`);
    sel.value = o.value;
    sel.dispatchEvent(new Event("change", { bubbles: true }));
  };
  const linearize = async (n) => {
    await app.press("the run's state now");
    if (!(await until(() => S().linear.runs.length === n, 120000))) throw new Error("not linearized");
  };

  // R301: die Anlage
  await model(app, "R301.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null, linear: { runs: [], inputs: ["TA301"], outputs: ["TI301_PV"] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");

  // eingeschwungen (er startet im Arbeitspunkt), linearisiert: Modes, Pole und Nullstellen
  st.setMoMode("realtime");
  st.setPace(600);
  await app.simulate();
  await until(() => S().mo?.t > 1800);
  app.useS.setState({ panel: "linear" });
  await app.settle(300);
  await linearize(1);
  await st.moStop();
  await app.press("Modes");
  await app.shot("02-modes");
  await app.press("Poles & zeros");
  channel("TA301 → TI301_PV");
  await app.settle(300);
  await app.shot("03-pole-nullstellen");
  const r = S().linear.runs[0];
  await app.invoke("scene_log", { message: `R301 ${JSON.stringify({ label: r.label, modes: r.analysis.modes.map((m) => [m.re, m.im]), dc: r.analysis.channels.map((c) => [r.lin.inputs[c.input], r.lin.outputs[c.output], c.dc_gain]) })}` });

  // R301R: mit Aufschaltung
  await model(app, "R301R.mo");
  app.useS.setState({ moMode: "design", panel: null, linear: { runs: [], inputs: ["TA301"], outputs: ["TI301_PV"] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("04-anlage-sga");

  // derselbe Sprung der Außentemperatur, 20 -> 10 degC: erst ohne, dann mit Aufschaltung
  st.setMoMode("realtime");
  st.setPace(600);
  await app.simulate();
  await until(() => S().mo?.t > 10);
  st.moSet("TY301_ON", 0);
  // (nur die Reaktortemperatur im Bild: ihre Abweichung von wenigen Zehntel Kelvin)
  st.removeTrace("FI302_PV");
  await until(() => S().mo?.t > 1800);
  st.moSet("TA301", 10);
  await until(() => S().mo?.t > 12600);
  st.moSet("TA301", 20);
  await until(() => S().mo?.t > 23400);
  st.moSet("TY301_ON", 1);
  await until(() => S().mo?.t > 25200);
  st.moSet("TA301", 10);
  await until(() => S().mo?.t > 36000, 120000);
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  await app.shot("05-sprung");

  // der geschlossene Kreis (ohne Analysepunkt L), Außentemperatur -> Reaktortemperatur: mit und ohne
  await st.moStop();
  app.useS.setState({ items: S().items.map((it) => (it.t === "conn" && it.ap === "loop" ? { ...it, ap: undefined } : it)) });
  await app.settle(300);
  st.setPace(600);
  await app.simulate();
  await until(() => S().mo?.t > 600);
  app.useS.setState({ panel: "linear" });
  await app.settle(300);
  await linearize(1);
  st.moSet("TY301_ON", 0);
  await until(() => S().mo?.t > 900);
  await linearize(2);
  await st.moStop();
  await app.press("Bode");
  channel("TA301 → TI301_PV");
  await app.settle(300);
  await app.shot("06-bode-geschlossen");
  const g = S().linear.runs.map((x) => x.analysis.channels.find((c) => x.lin.inputs[c.input] === "TA301" && x.lin.outputs[c.output] === "TI301_PV"));
  await app.invoke("scene_log", { message: `R301R ${JSON.stringify(g.map((c) => c && Math.max(...c.mag_db)))}` });
}
