// Übung „Verdichter“: K101 im Design; in Echtzeit die Drehzahl auf 1 kW Wellenleistung gestellt;
// dann der Polytropenexponent 1,5 statt 1,4, bei derselben Drehzahl.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  await model(app, "K101.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");
  st.setMoMode("realtime");
  st.setPace(1);
  await app.simulate();
  await until(() => S().mo?.t > 2);
  st.moSet("K101_N", 92.3);
  await until(() => S().mo?.t > 5);
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  await app.shot("02-1kw");
  await st.moStop();
  // der Polytropenexponent 1,5: im Design geändert, dann wieder in Echtzeit bei 92,3 %
  st.setMoMode("design");
  app.useS.setState({ items: S().items.map((it) => (it.t === "sym" && it.attrs.InstName === "k101" ? { ...it, attrs: { ...it.attrs, Modifiers: it.attrs.Modifiers.replace("PolytropicExponent = 1.4", "PolytropicExponent = 1.5") } } : it)) });
  await app.settle(400);
  st.setMoMode("realtime");
  st.setPace(1);
  await app.simulate();
  await until(() => S().mo?.t > 2);
  st.moSet("K101_N", 92.3);
  await until(() => S().mo?.t > 5);
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  await app.shot("03-polytrop");
  await st.moStop();
}
