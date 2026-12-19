import { $, wire } from "./network";
const symbols = "Li Be B C N O F Ne Na Mg Al Si P S Cl Ar".split(" ");
const path = [];
const group = (n) => [1, 2, 13, 14, 15, 16, 17, 18][(n - 3) % 8];
function redraw() {
  const last = path.at(-1),
    len = path.length;
  $("sum").textContent = path.reduce((a, b) => a + b, 0);
  $("tiles").replaceChildren(
    ...symbols.map((s, i) => {
      const n = i + 3,
        b = document.createElement("button");
      b.innerHTML = "<small>" + n + "</small>" + s;
      b.classList.toggle("used", path.includes(n));
      b.disabled =
        len === 5 ||
        path.includes(n) ||
        (len > 0 &&
          (len % 2 ? last < 11 !== n < 11 : group(last) !== group(n)));
      b.onclick = () => {
        path.push(n);
        redraw();
      };
      return b;
    }),
  );
  const score = path
    .slice(1)
    .reduce((v, n, i) => v + (group(n) - group(path[i])) ** 2, 0);
  $("path").textContent =
    (path.map((n) => symbols[n - 3]).join(" → ") || "Choose a tile") +
    " · " +
    (len === 5
      ? $("sum").textContent === "51"
        ? score + " pts"
        : "Miss · undo a move"
      : len
        ? len % 2
          ? "Same period"
          : "Same group"
        : "0 / 5");
}
$("undo").onclick = () => {
  path.pop();
  redraw();
};
redraw();
wire(
  "play",
  () => {
    if (path.length !== 5 || $("sum").textContent !== "51")
      throw Error("Complete a path totaling 51");
    return [JSON.stringify(path)];
  },
  "best",
  (user) => [user],
  (d) => {
    $("result").textContent = d.path
      ? "Best · " +
        d.score +
        " pts · " +
        d.path.map((n) => symbols[n - 3]).join(" → ")
      : "No recorded path";
  },
);
