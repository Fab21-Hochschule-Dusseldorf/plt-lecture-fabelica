// Übung „Zweipunktregler“: H101 im Design; vier Stunden Heizbetrieb in Simulate mit der
// Hysterese 1 K, die Temperatur des Heizkörpers dazu geplottet; dann mit 0,25 K.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  // (die Übersichtskarte unten rechts verdeckt sonst einen Teil des Diagramms)
  const shot = async (id) => {
    const m = document.querySelector("[aria-label='Graph minimap']");
    if (m) m.style.display = "none";
    await app.shot(id);
  };
  await model(app, "H101.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await shot("01-anlage");
  st.setMoMode("simulate");
  await app.simulate();
  if (!(await until(() => S().mo?.done, 120000))) throw new Error("Simulate did not end");
  await app.addTrace("radiator.T - 273.15", "radiator.T - 273.15", "°C");
  await app.settle(400);
  await shot("02-zyklen");
  // (die Hysterese 0,25 K)
  app.useS.setState({ items: S().items.map((it) => (it.t === "sym" && it.attrs.InstName === "tic101" ? { ...it, attrs: { ...it.attrs, Modifiers: it.attrs.Modifiers.replace("bandwidth = 1", "bandwidth = 0.25") } } : it)) });
  await app.settle(300);
  const first = S().mo?.id;
  await app.simulate();
  if (!(await until(() => S().mo?.id !== first && S().mo?.done, 120000))) throw new Error("Simulate did not end");
  await app.settle(400);
  await shot("03-hysterese-klein");
}
