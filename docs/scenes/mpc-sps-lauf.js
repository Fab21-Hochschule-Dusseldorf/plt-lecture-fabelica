// Praktikum „Modellprädiktive Regelung auf der SPS“, der Lauf an der SPS: LIC201K in Real time, über
// PROFINET mit der Station des Gerätesimulators gekoppelt, deren Kanäle die SPS liest und schreibt; auf
// der SPS läuft LIC201C_Example (aus LIC201C.xml importiert, Task 2 s). Der Test der Übung von Hand
// gestellt: Sollwert 1,7 m bei 60 s, Ablauf 90 % bei 300 s, Sollwert 1,2 m bei 420 s; 12 Minuten.
// Braucht die laufende SPS, den Gerätesimulator (127.0.0.1:8099) und FABELICA_SCENE_LIMIT=1500.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  const pn = "http://127.0.0.1:8099";
  const station = (await app.invoke("profinet_browse", { url: pn, node: null }))[0]?.id;
  if (!station) throw new Error("no station at " + pn);
  await model(app, "LIC201K.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "profinet", port: 4840, url: "", template: "", pn,
    channels: { LT201_MA: station + "/3.1.in.0", SP201_MA: station + "/3.1.in.2", V201_MA: station + "/4.1.out.1" } }, panel: null, sel: [] });
  st.setMoMode("realtime");
  st.setPace(1);
  await app.simulate();
  if (!(await until(() => S().mo?.t > 1))) throw new Error("the run did not start: " + JSON.stringify(S().sim?.log?.slice(-5)));
  if (S().sim?.log?.some((l) => l.startsWith("error: PROFINET"))) throw new Error(S().sim.log.find((l) => l.startsWith("error: PROFINET")));
  app.useS.setState({ traces: [] });
  for (const n of ["LT201_MA", "SP201_MA", "V201_MA"]) await st.addTrace(n, n, "mA");
  const names = S().sim.signals.map((s) => s.name);
  const rows = [], todo = [[60, "LIC201_SP", 1.7], [300, "V202_Y", 90], [420, "LIC201_SP", 1.2]];
  let last = -1;
  while (S().mo && !S().mo.done && S().mo.t < 720) {
    const t = Math.floor(S().mo.t);
    while (todo.length && S().mo.t >= todo[0][0]) { const [, n, v] = todo.shift(); st.moSet(n, v); }
    if (t !== last) {
      rows.push([Math.round(S().mo.t * 10) / 10, ...S().mo.values.map((v) => Math.round(v * 1e4) / 1e4)]);
      last = t;
    }
    await app.sleep(100);
  }
  // (das untere Feld zu: seine Kanäle nennen die Station)
  app.useS.setState({ panel: null });
  const m = document.querySelector("[aria-label='Graph minimap']");
  if (m) m.style.display = "none";
  await app.settle(500);
  await app.shot("01-lauf");
  await st.moStop();
  await app.invoke("scene_log", { message: "SERIES " + JSON.stringify({ names, rows }) });
}
