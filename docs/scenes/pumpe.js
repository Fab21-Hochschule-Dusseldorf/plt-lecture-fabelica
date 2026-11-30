// Übung „Pumpe“: P201 im Design; in Echtzeit bei halber Drehzahl, mit der hydraulischen Leistung
// als Trend und den Signalen.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  await model(app, "P201.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");
  st.setMoMode("realtime");
  st.setPace(1);
  await app.simulate();
  await until(() => S().mo?.t > 2);
  await app.addTrace("P hydr. (kW)", "(PI201_PV - 1)*FI201_PV/36", "kW");
  await until(() => S().mo?.t > 5);
  st.moSet("P201_N", 50);
  await until(() => S().mo?.t > 12);
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  // (das Feld im Tab Signals zeigt, was gesetzt ist, wie nach dem Tippen)
  const f = document.querySelector("input[aria-label='Set P201_N']");
  if (f) f.value = "50";
  await app.shot("02-halbe-drehzahl");
  await st.moStop();
}
