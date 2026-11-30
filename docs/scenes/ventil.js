// Übung „Ventil und Anlagenkennlinie“: V201 im Design; in Echtzeit das Ventil voll offen, die
// Signale; dann V201K (Rampe der Stellung) in Simulate, die Betriebskennlinien.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  await model(app, "V201.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");
  st.setMoMode("realtime");
  st.setPace(1);
  await app.simulate();
  await until(() => S().mo?.t > 4);
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  // (die Übersichtskarte unten rechts verdeckte den Abfluss)
  const m = document.querySelector("[aria-label='Graph minimap']");
  if (m) m.style.display = "none";
  await app.shot("02-voll-offen");
  await st.moStop();
  await model(app, "V201K.mo");
  app.useS.setState({ moMode: "design", panel: null });
  await app.settle(400);
  st.setMoMode("simulate");
  await app.simulate();
  if (!(await until(() => S().mo?.done, 120000))) throw new Error("Simulate did not end");
  await app.shot("03-betriebskennlinie");
}
