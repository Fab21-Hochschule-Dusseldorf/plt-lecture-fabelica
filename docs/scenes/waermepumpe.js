// Übung „Wärmepumpe“: WP101 im Design; in Echtzeit das Expansionsventil von 35 auf 38,4 % (10 K
// Überhitzung), dann die Verdichterdrehzahl auf 70 % (die Überhitzung bricht ein, der Verdampfer läuft
// über); WP101R mit dem Überhitzungsregler TDIC101: die lineare Analyse im Ruhezustand, dann derselbe
// Drehzahlsprung. Braucht Fabelica.Process.Refrigeration und Fabelica.Media.R134a (fabelica-Branch plt-hp):
// läuft erst, wenn sie in fabelica sind.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000, what = "") => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); if (what && !f()) throw new Error(`timed out: ${what} (t = ${S().mo?.t})`); return !!f(); };
  const S = () => app.useS.getState();
  // the trend: superheat, subcooling, COP (and the valve); pressures and temperatures in Signals
  const keep = ["TDI101_PV", "TDI103_PV", "COP", "tv104.Position"];
  const trend = async () => {
    await until(() => S().traces.length > 0, 60000, "the trend");
    app.useS.setState({ traces: S().traces.filter((t) => keep.includes(t.expr)) });
    await app.settle(400);
  };

  await model(app, "WP101.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null, linear: { runs: [], inputs: [], outputs: [] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");

  // WP101: 35 % → 38,4 % (10 K), dann 70 % Drehzahl
  st.setMoMode("realtime");
  st.setPace(10);
  await app.simulate();
  await until(() => S().mo?.t > 60, 120000, "35 %");
  st.moSet("TV104_Y", 38.4);
  await until(() => S().mo?.t > 180, 120000, "10 K");
  await trend();
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  await app.shot("02-ueberhitzung");
  st.moSet("SC102_Y", 70);
  await until(() => S().mo?.t > 300, 120000, "70 %");
  await trend();
  await app.shot("03-teillast");
  await st.moStop();

  // WP101R: im Ruhezustand linearisiert, dann 70 % Drehzahl
  await model(app, "WP101R.mo");
  app.useS.setState({ moMode: "design", panel: null, linear: { runs: [], inputs: [], outputs: [] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("04-regler");
  st.setMoMode("realtime");
  st.setPace(10);
  await app.simulate();
  await until(() => S().mo?.t > 2);
  await app.addTrace("tv104.Position", "tv104.Position", "%");
  await until(() => S().mo?.t > 120, 120000, "steady");
  app.useS.setState({ panel: "linear" });
  await app.settle(300);
  await app.press("the run's state now"); // (eingeschwungen; die Suche "steady state" braucht hier über 10 min)
  await until(() => S().linear.runs.length === 1, 120000, "linearized");
  await trend();
  await app.shot("06-linear");
  const m = S().linear.runs.map((r) => r.analysis.channels.find((c) => c.margins)?.margins);
  await app.invoke("scene_log", { message: `WP101R ${JSON.stringify(m)}` });
  const t0 = S().mo?.t ?? 0;
  st.moSet("SC102_Y", 70);
  await until(() => S().mo?.t > t0 + 120, 120000, "70 % geregelt");
  await trend();
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  await app.shot("05-regelung");
  await st.moStop();
}
