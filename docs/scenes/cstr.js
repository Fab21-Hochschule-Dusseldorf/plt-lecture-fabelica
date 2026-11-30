// Übung „CSTR mit Reaktionsenthalpie“: R304 im Design; im Arbeitspunkt linearisiert (Modes);
// in Echtzeit fällt die Kühlwasserpumpe aus: die Temperatur steigt, bei 95 degC schließt die
// Schutzeinrichtung den Zulauf, die angesammelten Edukte reagieren weiter; ein zweiter Lauf, in dem
// nach der Abschaltung der Abstopper eingespritzt wird.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  const v = (name) => S().mo?.values?.[S().sim?.signals?.findIndex((s) => s.name === name) ?? -1];

  await model(app, "R304.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null, linear: { runs: [], inputs: [], outputs: [] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");

  // im Arbeitspunkt: die Modes des offenen Kreises
  st.setMoMode("realtime");
  st.setPace(60);
  await app.simulate();
  await until(() => S().mo?.t > 300);
  app.useS.setState({ panel: "linear" });
  await app.settle(300);
  await app.press("the run's state now");
  if (!(await until(() => S().linear.runs.length === 1, 120000))) throw new Error("not linearized");
  await app.press("Modes");
  await app.shot("02-modes");

  // die Kühlwasserpumpe fällt aus; kurz danach noch einmal linearisiert
  const tf = S().mo.t;
  st.moSet("P305_ON", 0);
  await until(() => S().mo?.t > tf + 60);
  await app.press("the run's state now");
  await until(() => S().linear.runs.length === 2, 120000);
  app.useS.setState({ linear: { ...S().linear, runs: S().linear.runs.slice(1) } });
  await app.settle(300);
  await app.press("Modes");
  await app.shot("03-modes-ohne-kuehlung");
  st.setPace(600);
  await until(() => S().mo?.t > 11000, 120000);
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  await app.shot("04-runaway");
  await st.moStop();

  // noch einmal: nach der Abschaltung der Abstopper
  st.setPace(600);
  await app.simulate();
  await until(() => S().mo?.t > 300);
  st.moSet("P305_ON", 0);
  await until(() => (v("TI304_PV") ?? 0) >= 93, 90000);
  st.setPace(10);
  await until(() => (v("TI304_PV") ?? 0) >= 95, 60000);
  st.moSet("QY306", 0);
  st.setPace(600);
  await until(() => S().mo?.t > 11000, 120000);
  await app.settle(400);
  await app.shot("05-abstopper");
  await st.moStop();
}
