// Übung „Plattenwärmeübertrager“: W202 im Design; in Echtzeit der Auslegungspunkt, dann das Wasser
// auf 90 °C und der Ölstrom um 30 % gesenkt (Trends). W202R: zuerst wie die Studierenden ihn bauen
// (lineares Ventil, k = 10 %/K, Ti = 3 s), der Ölstrom gesenkt: der Kreis schwingt; dann W202R, wie
// er ist (gleichprozentig, k = 3 %/K, Ti = 5 s). Braucht Fabelica.Process.HeatExchangers.PlateHeatExchanger
// und Fabelica.Media.ThermalOil (fabelica, Branch plt-hx).
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  const edit = (inst, from, to) => app.useS.setState({ items: S().items.map((it) => (it.t === "sym" && it.attrs.InstName === inst ? { ...it, attrs: { ...it.attrs, Modifiers: it.attrs.Modifiers.replace(from, to) } } : it)) });
  // (the trend from t0 to now: the start-up from 20 °C left out)
  const trend = async (t0) => { st.setPlot({ zoom: [t0, S().mo.t] }); await app.settle(400); };
  await model(app, "W202.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");
  st.setMoMode("realtime");
  st.setPace(5);
  await app.simulate();
  await until(() => S().mo?.t > 40);
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  await app.shot("02-auslegung");
  st.moSet("T202", 90);
  await until(() => S().mo?.t > 70);
  await trend(30);
  await app.shot("03-wasser-90");
  st.moSet("T202", 80);
  await until(() => S().mo?.t > 100);
  st.moSet("F201", 0.63);
  await until(() => S().mo?.t > 130);
  await trend(90);
  await app.shot("04-oel-minus-30");
  await st.moStop();
  // the loop as Aufgabe 7 builds it: linear valve, k = 10 %/K, Ti = 3 s; the oil flow lowered
  await model(app, "W202R.mo");
  app.useS.setState({ moMode: "design", panel: null });
  edit("tv202", "Characteristic = Fabelica.Process.Valves.ValveCharacteristic.EqualPercentage, ", "");
  edit("tic203", "k = 3, Ti = 5", "k = 10, Ti = 3");
  await app.settle(400);
  st.setMoMode("realtime");
  st.setPace(5);
  await app.simulate();
  await until(() => S().mo?.t > 2);
  await app.addTrace("tic203.y", "tic203.y", "%");
  await until(() => S().mo?.t > 40);
  st.moSet("F201", 0.63);
  await until(() => S().mo?.t > 130, 90000);
  await trend(30);
  await app.shot("05-schwingung");
  await st.moStop();
  // W202R as it is: equal-percentage valve, k = 3 %/K, Ti = 5 s (the edits undone: no second load
  // of an edited document)
  app.useS.setState({ moMode: "design" });
  edit("tv202", "Kvs = 6.3, ", "Kvs = 6.3, Characteristic = Fabelica.Process.Valves.ValveCharacteristic.EqualPercentage, ");
  edit("tic203", "k = 10, Ti = 3", "k = 3, Ti = 5");
  await app.settle(400);
  st.setMoMode("realtime");
  st.setPace(5);
  await app.simulate();
  await until(() => S().mo?.t > 2);
  await app.addTrace("tic203.y", "tic203.y", "%");
  await until(() => S().mo?.t > 90);
  st.moSet("F201", 0.63);
  await until(() => S().mo?.t > 140, 90000);
  await trend(80);
  await app.shot("06-gleichprozentig");
  await st.moStop();
}
