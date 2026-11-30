// Übung „Totzeit“: F101 im Design; in Echtzeit ein Sollwertsprung 100 → 120 t/h (die Waage folgt der
// Aufgabe 20 s später), eine Störung von −20 t/h an der Aufgabe, derselbe Sollwertsprung mit
// dreifacher Reglerverstärkung (instabil); F101R mit Smith-Prädiktor: Anlage, Sollwertsprung,
// Störung, sein Kreis linear (mit k = 0,5 und mit F101s k = 0,05), und ein Band, das langsamer läuft,
// als das Modell im Regler annimmt.
// Braucht rumoca mit der Korrektur von delay() (Branch plt-delay): ohne sie liest das Band seine
// Historie über den Knick der Aufgabe hinweg kubisch, und die Waage bricht vor dem Anstieg ein.
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000, what = "") => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); if (what && !f()) throw new Error(`timed out: ${what} (t = ${S().mo?.t})`); return !!f(); };
  const S = () => app.useS.getState();
  const modify = (inst, from, to) =>
    app.useS.setState({ items: S().items.map((it) => (it.t === "sym" && it.attrs.InstName === inst ? { ...it, attrs: { ...it.attrs, Modifiers: it.attrs.Modifiers.replace(from, to) } } : it)) });
  // a run in Real time: an input set at 30 s (the set point to 120 t/h), a picture at `at` s
  const step = async (shot, at, name = "FIC101_SP", value = 120) => {
    st.setMoMode("realtime");
    st.setPace(10);
    await app.simulate();
    await until(() => S().mo?.t > 30, 60000, "30 s");
    st.moSet(name, value);
    await until(() => S().mo?.t > at, 120000, `${at} s`);
    app.useS.setState({ panel: "signals" });
    await app.shot(shot);
    await st.moStop();
    st.setMoMode("design");
    app.useS.setState({ panel: null });
    await app.settle(400);
  };

  await model(app, "F101.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null, linear: { runs: [], inputs: [], outputs: [] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");
  await step("02-sollwert", 230);
  await step("08-stoerung", 230, "Z_AUFGABE", -20);

  // dreifache Verstärkung: k = 0,15 liegt knapp über der kritischen
  modify("fic101", "k = 0.05", "k = 0.15");
  await app.settle(300);
  await step("03-instabil", 600);

  // F101R: der Smith-Prädiktor
  await model(app, "F101R.mo");
  app.useS.setState({ moMode: "design", panel: null, linear: { runs: [], inputs: [], outputs: [] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("04-smith-anlage");
  await step("05-smith-sollwert", 180);
  await step("09-smith-stoerung", 180, "Z_AUFGABE", -20);

  // sein Kreis linear: k = 0,5, dann F101s k = 0,05 (die Totzeit sieht die Linearisierung nicht)
  st.setMoMode("realtime");
  st.setPace(10);
  await app.simulate();
  await until(() => S().mo?.t > 20, 60000, "20 s");
  app.useS.setState({ panel: "linear" });
  await app.settle(300);
  await app.press("steady state");
  await until(() => S().linear.runs.length === 1, 120000, "linearized 1");
  modify("fic101", "k = 0.5", "k = 0.05");
  await app.settle(300);
  await app.press("steady state");
  await until(() => S().linear.runs.length === 2, 120000, "linearized 2");
  await st.moStop();
  await app.settle(400);
  await app.shot("06-smith-bode");
  await app.invoke("scene_log", { message: `LOOP ${JSON.stringify(S().linear.runs.map((r) => r.analysis.channels.find((c) => c.margins)?.margins))}` });

  // das Band läuft mit 1,2 m/s statt 1,5 m/s: 25 s Totzeit, das Modell im Regler bleibt bei 20 s
  modify("fic101", "k = 0.05", "k = 0.5");
  modify("belt", "delayTime = 30/1.5", "delayTime = 30/1.2");
  app.useS.setState({ moMode: "design", panel: null, linear: { runs: [], inputs: [], outputs: [] } });
  await app.settle(400);
  await step("07-smith-falsch", 600);
}
