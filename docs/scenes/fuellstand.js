// Übung „Praktikum: Füllstandsregelung“: die Strecke LIC003 im Design; LIC003R mit
// Verriegelungen und P-Regler im Design und in Echtzeit bis in den Beharrungszustand; der Dialog der
// OPC UA-Kopplung als Client einer Soft-SPS (LIC003K; gezeigt, nicht verbunden).
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  const off = { mode: "off", port: 4840, url: "", template: "" };
  // (die Übersichtskarte unten rechts verdeckte den Abfluss des hohen Diagramms)
  const shot = async (id) => {
    const m = document.querySelector("[aria-label='Graph minimap']");
    if (m) m.style.display = "none";
    await app.shot(id);
  };
  await model(app, "LIC003.mo");
  await app.theme("light");
  app.useS.setState({ coupling: off, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await shot("01-anlage");
  await model(app, "LIC003R.mo");
  app.useS.setState({ coupling: off, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await shot("02-verriegelung");
  st.setMoMode("realtime");
  st.setPace(10);
  await app.simulate();
  await until(() => S().mo?.t > 900, 150000);
  app.useS.setState({ panel: "signals" });
  await app.settle(400);
  await shot("03-regelung");
  await st.moStop();
  await model(app, "LIC003K.mo");
  app.useS.setState({ coupling: off, panel: null });
  st.setMoMode("realtime");
  await app.settle(400);
  // (der Dialog wie für eine Soft-SPS auf demselben Rechner ausgefüllt; nur gezeigt)
  app.useS.setState({ coupling: { mode: "client", port: 4840, url: "opc.tcp://127.0.0.1:4840", template: "ns=4;s=|var|SPS.Application.PLC_PRG.{name}", user: "student", secure: true, nodes: {} } });
  app.useS.setState({ dialog: { k: "coupling" } });
  await app.settle(600);
  await app.shot("04-kopplung");
  app.useS.setState({ dialog: null, coupling: off });
}
