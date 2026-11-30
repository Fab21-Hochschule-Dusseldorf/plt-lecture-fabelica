// Übung „Wärmeübertrager: Datenblatt und k-Wert“: W201 im Design; k aus Aufgabe 2 eingetragen (das
// Modell hat einen Platzhalter), in Echtzeit der Betriebspunkt des Datenblatts; dann Massenstrom 2
// halbiert. Braucht Fabelica.Process.HeatExchangers.PlateHeatExchanger (fabelica, Branch plt-hx).
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  await model(app, "W201.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");
  // (Aufgabe 3: K = 8923 W/(m2 K) in w201)
  app.useS.setState({ items: S().items.map((it) => (it.t === "sym" && it.attrs.InstName === "w201" ? { ...it, attrs: { ...it.attrs, Modifiers: it.attrs.Modifiers.replace("K = 5000", "K = 8923") } } : it)) });
  await app.settle(300);
  st.setMoMode("realtime");
  st.setPace(2);
  await app.simulate();
  await until(() => S().mo?.t > 25);
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  await app.shot("02-betriebspunkt");
  st.moSet("F2", 0.375);
  await until(() => S().mo?.t > 50);
  await app.shot("03-halber-strom");
  await st.moStop();
}
