// Every formula in docs/**/*.md parses with the shipped KaTeX (one that does not shows as raw TeX).
//   node scripts/check-math.js
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, "..", "docs");
const katex = require(path.join(root, "assets/katex/katex.min.js"));
const md = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) =>
  e.isDirectory() ? md(path.join(d, e.name)) : e.name.endsWith(".md") ? [path.join(d, e.name)] : []);
let bad = 0;
for (const f of md(root)) {
  const text = fs.readFileSync(f, "utf8").replace(/```[\s\S]*?```/g, "").replace(/`[^`\n]+`/g, "");
  for (const [, block, inline] of text.matchAll(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g)) {
    try { katex.renderToString(block ?? inline, { displayMode: !!block, throwOnError: true }); }
    catch (e) { bad++; console.log(`${path.relative(path.join(root, ".."), f)}: ${e.message}`); }
  }
}
console.log(bad ? `math: ${bad} problem(s)` : "math: ok");
process.exit(bad ? 1 : 0);
