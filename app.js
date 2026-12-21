import { $, wire } from "./network";
const prompts = [
  [
    "Lose one.",
    "Which period 3 metal forms a +1 ion by losing its sole outer electron? Explain the resulting configuration.",
  ],
  [
    "Lose two.",
    "Which period 3 metal loses both 3s electrons to form a +2 ion? Explain why the charge is positive.",
  ],
  [
    "Stay full.",
    "Which period 3 noble gas resists forming simple ions? Explain using the outer subshells.",
  ],
  [
    "Complete!",
    "All three explanations passed. Your final score is stored on Studionet.",
  ],
];
let level = 0,
  choice = "";
function board(record = {}) {
  level = record.level || 0;
  $("round").textContent =
    level === 3
      ? "COURSE COMPLETE"
      : "PERIOD 3 / CHALLENGE " + (level + 1) + " OF 3";
  $("title").textContent = prompts[level][0];
  $("question").textContent = prompts[level][1];
  $("sum").textContent = record.score || 0;
  choice = "";
  $("pick").textContent = level === 3 ? "Course finished" : "Select an element";
  $("answer").disabled = level === 3;
  $("tiles").replaceChildren(
    ..."Na Mg Al Si P S Cl Ar".split(" ").map((s, i) => {
      const button = document.createElement("button");
      button.innerHTML = "<small>" + (i + 11) + "</small>" + s;
      button.disabled = level === 3;
      button.onclick = () => {
        choice = s;
        document.querySelectorAll("#tiles button").forEach((b) => {
          b.classList.toggle("used", b === button);
          b.setAttribute("aria-pressed", String(b === button));
        });
        $("pick").textContent = "Explain your choice · " + s;
      };
      return button;
    }),
  );
}
function render(r, mine) {
  if (mine || !r.last) {
    board(r);
    if (r.last?.grade === "SOUND") $("answer").value = "";
  }
  $("result").textContent = r.last
    ? [
        (mine ? "Your record" : "Public example") +
          " · " +
          r.score +
          " pts · " +
          r.level +
          "/3 solved",
        r.last.symbol + " · " + r.last.grade,
        r.last.answer,
        "Reference configuration · " + r.last.facts[3],
      ].join("\n")
    : "No attempts yet";
}
board();
wire(
  "explain",
  () => {
    if (level === 3 || !choice || $("answer").value.trim().length < 12)
      throw Error("Pick an element and explain it in at least 12 characters.");
    return [choice, $("answer").value.trim()];
  },
  "best",
  (u) => [u],
  render,
  (r) => {
    if ((r.level || 0) !== level) {
      render(r, true);
      throw Error(
        "Progress updated. Check the current question before sending.",
      );
    }
  },
);
