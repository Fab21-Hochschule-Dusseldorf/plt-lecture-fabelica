// Übung „Hausheizung mit Störgrößenaufschaltung“: H102 im Design; in Echtzeit die Außentemperatur
// von 0 auf −10 °C (das Ventil läuft an seinen Anschlag, der Raum kühlt aus), dann der Vorlauf von
// Hand auf 65 °C; H102R (Heizkurve) mit demselben Sprung; die lineare Analyse von H102 (Regelkreis,
// Stör- und Stellverhalten) und von H102R (Störverhalten mit und ohne Heizkurve).
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000, what = "") => { const end = Date.now() + ms; while (!f() && Date.now() < end) await app.sleep(100); if (what && !f()) throw new Error(`timed out: ${what} (t = ${S().mo?.t})`); return !!f(); };
  const S = () => app.useS.getState();
  const h = (x) => x * 3600;
  // the trend: the temperatures only, on a scale of their own (the valve and the flow in Signals)
  const trend = async () => {
    await until(() => S().traces.length > 0, 60000, "the trend");
    app.useS.setState({ traces: S().traces.filter((t) => ["TI101_PV", "TI102_PV", "TI103_PV"].includes(t.expr)) });
  };
  const channel = (has) => {
    const sel = document.querySelector("select[aria-label='Channel']"), o = [...sel.options].find((x) => x.text.includes(has));
    if (!o) throw new Error(`no channel ${has}: ${[...sel.options].map((x) => x.text)}`);
    sel.value = o.value;
    sel.dispatchEvent(new Event("change", { bubbles: true }));
  };
  const linearize = async (n) => {
    await app.press("steady state");
    await until(() => S().linear.runs.length === n, 120000, `linearized ${n}`);
    await app.settle(400);
  };

  await model(app, "H102.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null, linear: { runs: [], inputs: [], outputs: [] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");

  // H102: −10 °C außen bei 52,5 °C Vorlauf, dann 65 °C Vorlauf
  st.setMoMode("realtime");
  st.setPace(600);
  await app.simulate();
  await trend();
  await until(() => S().mo?.t > h(1), 60000, "1 h");
  st.moSet("T_AUSSEN", -10);
  await until(() => S().mo?.t > h(14), 300000, "14 h");
  app.useS.setState({ panel: "signals" });
  await app.shot("02-ohne-heizkurve");
  st.moSet("T_VORLAUF", 65);
  await until(() => S().mo?.t > h(30), 300000, "30 h");
  await app.shot("03-vorlauf-65");

  // H102 linear, an seinem Auslegungspunkt (0 °C außen; steady state sucht ihn vom Lauf aus): der
  // Regelkreis, Stör- und Stellverhalten
  st.moSet("T_VORLAUF", 52.5);
  st.moSet("T_AUSSEN", 0);
  await until(() => S().mo?.t > h(30.2), 60000, "30.2 h");
  app.useS.setState({ panel: "linear", linear: { runs: [], inputs: ["T_AUSSEN", "T_VORLAUF"], outputs: ["TI101_PV"] } });
  await app.settle(300);
  await linearize(1);
  await st.moStop();
  await app.settle(400);
  await app.shot("04-regelkreis");
  channel("T_AUSSEN → TI101_PV");
  await app.press("Step");
  await app.shot("05-stoerverhalten");
  channel("T_VORLAUF → TI101_PV");
  await app.shot("06-stellverhalten");

  // H102R: derselbe Sprung mit Heizkurve
  await model(app, "H102R.mo");
  app.useS.setState({ moMode: "design", panel: null, linear: { runs: [], inputs: ["T_AUSSEN"], outputs: ["TI101_PV"] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("07-heizkurve-anlage");
  st.setMoMode("realtime");
  st.setPace(600);
  await app.simulate();
  await trend();
  await until(() => S().mo?.t > h(1), 60000, "1 h");
  st.moSet("T_AUSSEN", -10);
  await until(() => S().mo?.t > h(14), 300000, "14 h");
  app.useS.setState({ panel: "signals" });
  await app.shot("08-mit-heizkurve");

  // H102R linear: das Störverhalten des geschlossenen Kreises, mit Heizkurve und ohne (k1 = 0)
  st.moSet("T_AUSSEN", 0);
  await until(() => S().mo?.t > h(14.2), 60000, "14.2 h");
  app.useS.setState({ panel: "linear" });
  await app.settle(300);
  await linearize(1);
  app.useS.setState({ items: S().items.map((it) => (it.t === "sym" && it.attrs.InstName === "heizkurve" ? { ...it, attrs: { ...it.attrs, Modifiers: it.attrs.Modifiers.replace("k1 = -1.25", "k1 = 0") } } : it)) });
  await app.settle(300);
  await linearize(2);
  await st.moStop();
  await app.press("Step");
  await app.shot("09-vergleich");
  await app.invoke("scene_log", { message: `RUNS ${JSON.stringify(S().linear.runs.map((r) => r.analysis.channels.map((c) => c.dc_gain)))}` });
}
