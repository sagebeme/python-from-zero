// Used by both pages: the light or dark theme, and your progress. Both stay in this browser.
// Progress looks like { "4": { done: "2026-12-23", files: { "kata.py": true } } }
(function () {
  const root = document.documentElement;
  const read = (key) => { try { return localStorage.getItem(key); } catch { return null; } };
  const write = (key, value) => { try { localStorage.setItem(key, value); } catch { /* a private window: not kept */ } };

  if (["light", "dark"].includes(read("python-theme"))) root.dataset.theme = read("python-theme");
  const dark = () => (root.dataset.theme || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light")) === "dark";

  document.addEventListener("DOMContentLoaded", () => {
    const button = document.getElementById("theme");
    const label = () => { button.textContent = dark() ? "Light" : "Dark"; };
    button.addEventListener("click", () => {
      root.dataset.theme = dark() ? "light" : "dark";
      write("python-theme", root.dataset.theme);
      label();
    });
    label();
  });

  let progress = {};
  try { progress = JSON.parse(read("python-progress")) || {}; } catch { /* broken: start again */ }
  const change = (day, how) => { how(progress[day] ??= {}); write("python-progress", JSON.stringify(progress)); };

  window.Shared = {
    isDone: (day) => Boolean(progress[day]?.done),
    doneOn: (day) => new Date(progress[day].done).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }),
    setDone: (day, on) => change(day, (d) => { if (on) d.done = new Date().toISOString(); else delete d.done; }),
    isTicked: (day, file) => Boolean(progress[day]?.files?.[file]),
    tick: (day, file, on) => change(day, (d) => { (d.files ??= {})[file] = on; }),
    escape: (text) => text.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]),
  };
})();
