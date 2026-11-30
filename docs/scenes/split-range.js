// Übung „Split-Range-Regelung“: R303 im Design; in Echtzeit aufgeheizt von 25 auf 80 degC, dann
// 25 kW Reaktionswärme (Kühlen), dann 10 kW Wärmebedarf (Heizen); an beiden Arbeitspunkten
// linearisiert, der offene Kreis im Bode-Diagramm übereinander.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  const linearize = async (n) => {
    await app.press("the run's state now");
    if (!(await until(() => S().linear.runs.length === n, 120000))) throw new Error("not linearized");
  };

  await model(app, "R303.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null, linear: { runs: [], inputs: [], outputs: [] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");

  st.setMoMode("realtime");
  st.setPace(600);
  await app.simulate();
  await until(() => S().mo?.t > 9000);
  st.moSet("QR303", 25);
  await until(() => S().mo?.t > 18000);
  app.useS.setState({ panel: "linear" });
  await app.settle(300);
  await linearize(1);
  st.moSet("QR303", -10);
  await until(() => S().mo?.t > 27000);
  await linearize(2);
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  await app.shot("02-verlauf");
  await st.moStop();
  app.useS.setState({ panel: "linear" });
  await app.settle(300);
  await app.press("Bode");
  await app.settle(300);
  await app.shot("03-bode");
  const m = S().linear.runs.map((r) => r.analysis.channels.find((c) => c.margins)?.margins);
  await app.invoke("scene_log", { message: `SPLIT ${JSON.stringify(m)}` });
}
