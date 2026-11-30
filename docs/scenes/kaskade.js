// Übung „Kaskadenregelung“: R302 im Design; in Echtzeit der Vordruck des Heizwassers von 3 auf
// 2 bar, mit einem Regelkreis; R302R (Kaskade) im Design, derselbe Sprung; der Innenkreis
// linearisiert (beide Kreise geöffnet), dann der Außenkreis (der Innenkreis geschlossen).
import { model } from "./lib.js";

export default async function (app) {
  const st = await import("/src/store.ts");
  const until = async (f, ms = 60000) => { for (let i = 0; i < ms / 100 && !f(); i++) await app.sleep(100); return !!f(); };
  const S = () => app.useS.getState();
  const linearize = async (n) => {
    await app.press("the run's state now");
    if (!(await until(() => S().linear.runs.length === n, 120000))) throw new Error("not linearized");
  };
  // (ein Analysepunkt L auf der Verbindung, die `has` enthält; null: keiner)
  const loopAt = (has, ap) => app.useS.setState({ items: S().items.map((it) => (it.t === "conn" && `${it.a} ${it.b}`.includes(has) ? { ...it, ap } : it)) });
  const run = async () => {
    st.setMoMode("realtime");
    st.setPace(60);
    await app.simulate();
    await until(() => S().mo?.t > 300);
    st.moSet("HW302_P", 2);
    await until(() => S().mo?.t > 3600, 90000);
    app.useS.setState({ panel: "signals" });
    await app.settle(400);
  };

  await model(app, "R302.mo");
  await app.theme("light");
  app.useS.setState({ coupling: { mode: "off", port: 4840, url: "", template: "" }, moMode: "design", panel: null, linear: { runs: [], inputs: [], outputs: [] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("01-anlage");
  await run();
  await app.shot("02-ohne-kaskade");
  await st.moStop();

  await model(app, "R302R.mo");
  app.useS.setState({ moMode: "design", panel: null, linear: { runs: [], inputs: [], outputs: [] } });
  await app.settle(800);
  await app.key(" ");
  await app.shot("03-anlage-kaskade");
  await run();
  await app.shot("04-mit-kaskade");
  await st.moStop();

  // Innenkreis: beide Kreise geöffnet (der Außenkreis „in Hand“)
  loopAt("fic302.u_s", "loop");
  await app.settle(300);
  st.setPace(600);
  await app.simulate();
  await until(() => S().mo?.t > 120);
  app.useS.setState({ panel: "linear" });
  await app.settle(300);
  await linearize(1);
  await st.moStop();
  await app.press("Bode");
  const sel = () => document.querySelector("select[aria-label='Channel']");
  const pick = (txt) => { const o = [...sel().options].find((x) => x.text === txt); if (!o) throw new Error(`no channel ${txt}`); sel().value = o.value; sel().dispatchEvent(new Event("change", { bubbles: true })); };
  pick("fic302.y → fv302_ACT.u (L) → fic302.y (L)");
  await app.settle(300);
  await app.shot("05-innenkreis");
  // Außenkreis: der Innenkreis geschlossen
  loopAt("fv302_ACT.u", undefined);
  app.useS.setState({ linear: { runs: [], inputs: [], outputs: [] } });
  await app.settle(300);
  await app.simulate();
  await until(() => S().mo?.t > 120);
  app.useS.setState({ panel: "linear" }); // (der Lauf hat Signals nach vorn geholt)
  await app.settle(300);
  await linearize(1);
  await st.moStop();
  pick("tic302.y → fic302.u_s (L) → tic302.y (L)");
  await app.settle(300);
  await app.shot("06-aussenkreis");
  const m = S().linear.runs.map((r) => r.analysis.channels.find((c) => c.margins)?.margins);
  await app.invoke("scene_log", { message: `KASKADE ${JSON.stringify(m)}` });
}
