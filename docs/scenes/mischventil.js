// Übung „3-Wege-Mischventil“: M101 im Design; in Echtzeit das Mischventil auf 40 °C gestellt;
// dann 5 kW Wärmeverlust.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  await model(app, "M101.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");
  st.setMoMode("realtime");
  st.setPace(5);
  await app.simulate();
  await until(() => S().mo?.t > 20);
  st.moSet("TV103_Y", 33.3);
  await until(() => S().mo?.t > 60);
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  await app.shot("02-40-grad");
  st.moSet("QV103", 5);
  await until(() => S().mo?.t > 100);
  await app.shot("03-verlust");
  await st.moStop();
}
