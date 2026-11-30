// Gemeinsames der Szenen: ein Modell aus docs/models/ als Dokument öffnen.
export async function model(app, name) {
  const path = decodeURIComponent(new URL(`../models/${name}`, import.meta.url).pathname).replace(/^\/@fs/, "");
  const [items] = await app.invoke("open_asc", { path });
  await app.load(items, name);
}
