// Übung „Heißdampf-Anlage“: HD100 im Design. (Die Läufe zeigen die Abbildungen aus
// scripts/figures/heissdampf.py.) Dann HD100A: im Design, die Anfahrkette, der Überhitzer und das
// Speisewasser vergrößert; in Echtzeit angefahren bis in den Betrieb (Kette und Kessel vergrößert);
// dann das Verbraucherventil ganz auf (Bruch der Leitung): PSL107 spricht an, die Kette geht in S5.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  // (wie weit die Szene kam: im Log von docs-shots.sh, falls sie hängen bleibt)
  const log = (m) => app.invoke("scene_log", { message: `heissdampf: ${m}` }).catch(() => {});
  const off = { mode: "off", port: 4840, url: "", template: "" };
  // (die Übersichtskarte unten rechts verdeckt sonst einen Teil des Diagramms)
  const shot = async (id) => {
    const m = document.querySelector("[aria-label='Graph minimap']");
    if (m) m.style.display = "none";
    await app.shot(id);
  };
  // (das Diagramm auf die genannten Bauteile vergrößert)
  const show = async (names) => {
    const idx = S().items.map((it, i) => (it.t === "sym" && names.includes(it.attrs.InstName) ? i : -1)).filter((i) => i >= 0);
    window.dispatchEvent(new CustomEvent("nomospice:show", { detail: idx }));
    await app.settle(500);
  };
  // (der Wert eines Signals im laufenden Lauf)
  const val = (name) => S().mo?.values[S().sim?.signals?.findIndex((s) => s.name === name) ?? -1];

  await log(`HD100 laden`);
  await model(app, "HD100.mo");
  await app.theme("light");
  app.useS.setState({ coupling: off, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");

  await log(`HD100A laden`);
  await model(app, "HD100A.mo");
  app.useS.setState({ coupling: off, moMode: "design", panel: null });
  await app.settle(800);
  await app.key(" ");
  await shot("02-hd100a");
  await show(["s0", "t7", "orS01", "norS34", "orS5", "notStart", "START", "SCHRITT", "orB1", "pic101"]);
  await shot("03-kette");
  await show(["ue", "swUE", "tic106", "orUE", "pi107", "fi108", "process", "xv107_ACT", "TIC106_SP"]);
  await shot("04-ueberhitzer");
  await show(["fw", "fb1", "li103", "lsl103", "lic102", "rv101", "fv101", "b1", "swP1", "orP1"]);
  await shot("05-speisewasser");
  await app.key(" ");

  // angefahren: START nach 10 s, dann bis in den Betrieb (S4 nach gut 8 min) und weiter bis 15 min;
  // im Trend der Schritt, der Druck und der Füllstand von B1
  await log(`Echtzeit, Lauf startet`);
  st.setMoMode("realtime");
  st.setPace(10);
  await app.simulate();
  if (!(await until(() => S().mo?.t > 10, 120000))) throw new Error("HD100A did not start");
  await log(`START gesetzt bei ${S().mo?.t} s`);
  st.moSet("START", 1);
  if (!(await until(() => S().traces.length >= 6, 30000))) throw new Error("no trend");
  for (const n of ["TI106_PV", "FI108_PV", "PIC101_Y"]) st.removeTrace(n);
  if (!(await until(() => val("SCHRITT") === 4 && S().mo?.t > 900, 400000))) throw new Error(`HD100A did not reach S4: step ${val("SCHRITT")} at ${S().mo?.t} s`);
  await log(`S4 erreicht bei ${S().mo?.t} s`);
  app.useS.setState({ panel: "signals" });
  st.setPlot({ zoom: [0, S().mo.t] });
  await show(["s0", "t7", "notStart", "fb1", "pi101", "lic102"]);
  await shot("06-angefahren");

  // die Leitung bricht: HV109 ganz auf; im Trend der Schritt, der Druck von B1 und der Dampfstrom
  const t0 = S().mo.t;
  st.removeTrace("LI102_PV");
  await app.addTrace("FI108_PV", "FI108_PV", S().sim?.units?.FI108_PV ?? "");
  await log(`HV109 auf bei ${S().mo?.t} s`);
  st.moSet("HV109_Y", 100);
  if (!(await until(() => val("SCHRITT") === 5 && S().mo?.t > t0 + 120, 300000))) throw new Error(`no S5: step ${val("SCHRITT")} at ${S().mo?.t} s`);
  app.useS.setState({ panel: null });
  st.setPlot({ zoom: [t0 - 60, S().mo.t] });
  await app.settle(400);
  await app.key(" ");
  await shot("07-leitungsbruch");
  await st.moStop();
}
