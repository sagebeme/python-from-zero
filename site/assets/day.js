// A lesson: day.html?d=4. Or any other page of the course: day.html?doc=GLOSSARY.md. It shows the repository's own file.
(async function () {
  const { days, phases, guides } = window.COURSE;
  const { isDone, doneOn, setDone, isTicked, tick, escape } = window.Shared;
  const asked = new URLSearchParams(location.search);
  const margin = document.getElementById("margin");
  const sheet = document.getElementById("sheet");
  const copied = document.getElementById("copied");

  function copyButton(text) {
    const button = document.createElement("button");
    button.className = "copy";
    button.type = "button";
    button.textContent = "Copy";
    button.setAttribute("aria-label", `Copy ${text.split("\n")[0]}`);
    button.addEventListener("click", async () => {
      const worked = await navigator.clipboard.writeText(text).then(() => true, () => false);
      button.textContent = copied.textContent = worked ? "Copied" : "Not copied";
      setTimeout(() => { button.textContent = "Copy"; copied.textContent = ""; }, 1500);
    });
    return button;
  }

  // Commands are copied one at a time, so that you see what each one does. Programs only make sense whole.
  // Output, messages and layouts have no button: nobody types those.
  function addCopyButtons(code) {
    if (!navigator.clipboard || !code.className || /language-(output|text|pycon)/.test(code.className)) return;   // browsers only allow copying on https and localhost
    const text = code.textContent.trimEnd();
    const isScript = /^#!|^\s+\S|<<EOF$/m.test(text.replace(/\\\n/g, ""));
    if (!/language-(bash|powershell)/.test(code.className) || isScript) {
      code.parentElement.classList.add("whole");
      code.parentElement.prepend(copyButton(text));
      return;
    }
    code.replaceChildren(...text.split(/(?<!\\)\n/).map((line) => {
      const row = document.createElement("span");
      row.className = "row";
      row.append(`${line}\n`);
      const command = line.replace(/(^|\s+)#\s.*$/, "");
      if (command.trim()) row.append(copyButton(command));
      return row;
    }));
  }

  // On your laptop the site is in /site/, and the lessons are one level up. Published, they're side by side.
  const base = new URL(location.pathname.includes("/site/") ? "../" : "./", location.href);
  const doc = asked.get("doc") || "";
  const day = days.find((d) => (doc ? `${d.dir}/README.md` === doc : d.day === Number(asked.get("d") || 1)));
  const file = new URL(day ? `${day.dir}/README.md` : doc || "README.md", base);
  const pathOf = (url) => decodeURIComponent(url.href.slice(base.href.length).split("#")[0]);
  if (!file.href.startsWith(base.href) || !file.pathname.endsWith(".md")) {
    sheet.innerHTML = '<h1>There\'s no such page</h1><p><a href="index.html">All hundred days</a></p>';
    return;
  }

  if (day) {
    const phase = phases[day.phase - 1];
    margin.innerHTML = `
      <p class="big"><small>Day</small>${day.day}</p>
      <p><a href="index.html#phase-${phase.phase}">Phase ${phase.phase}: ${escape(phase.title)}</a></p>
      <nav id="contents" aria-label="On this page"></nav>
      <details${day.files.length < 5 ? " open" : ""}><summary>Your files (${day.files.length})</summary>
      <ul>${day.files.map((f) => `<li><label><input type="checkbox" value="${escape(f)}"${isTicked(day.day, f) ? " checked" : ""}>
        <code>${escape(f)}</code></label></li>`).join("")}</ul></details>
      <h2>Commands</h2><pre><code class="language-bash">${[day.run, `python course.py test ${day.day}`].filter(Boolean).map(escape).join("\n")}</code></pre>
      <div class="done" id="done" aria-live="polite"></div>`;
    addCopyButtons(margin.querySelector("pre code"));
    margin.addEventListener("change", (event) => tick(day.day, event.target.value, event.target.checked));
    const box = document.getElementById("done");
    const draw = () => {
      box.innerHTML = isDone(day.day)
        ? `<span class="ok">Done on ${doneOn(day.day)}</span><br><button class="plain">Not done after all</button>`
        : '<button class="btn">The tests pass: done</button>';
    };
    box.addEventListener("click", (event) => {
      if (event.target.tagName !== "BUTTON") return;
      setDone(day.day, !isDone(day.day));
      draw();
      box.querySelector("button").focus();
    });
    draw();
    const link = (d, word) => (d ? `<a href="day.html?d=${d.day}">${word} Day ${d.day}: ${escape(d.title)}</a>` : "<span></span>");
    document.getElementById("next").innerHTML = link(days[day.day - 2], "Back to") + link(days[day.day], "On to");
  } else {
    margin.innerHTML = `<nav id="contents" aria-label="On this page"></nav>
      <h2>Pages</h2><ul class="guides">${guides.map((g) => `<li><a href="day.html?doc=${g.path}"${
      g.path === pathOf(file) ? ' aria-current="page"' : ""}>${escape(g.title)}</a></li>`).join("")}</ul>`;
  }

  const answer = await fetch(file).catch(() => null);
  if (!answer?.ok || !window.marked) {
    sheet.innerHTML = `<h1>This page didn't open</h1><p>Open the file itself: <a href="${escape(file.href)}">${escape(pathOf(file))}</a></p>`;
    return;
  }
  sheet.innerHTML = window.marked.parse(await answer.text());
  const title = sheet.querySelector("h1");
  if (day || doc !== "README.md") document.title = `${title.textContent} · Python from Zero`;
  if (day) title.textContent = day.title;   // the number is in the margin already
  const headings = [...sheet.querySelectorAll("h2")];
  for (const heading of sheet.querySelectorAll("h2, h3")) {   // the same names GitHub gives them, so links to them work
    heading.id = heading.textContent.toLowerCase().replace(/[^\w\- ]/g, "").replaceAll(" ", "-");
  }
  if (headings.length > 1) {
    document.getElementById("contents").innerHTML = `<details${innerWidth >= 900 ? " open" : ""}><summary>On this page</summary>
      <ul class="guides">${headings.map((h) => `<li><a href="#${h.id}">${escape(h.textContent)}</a></li>`).join("")}</ul></details>`;
  }
  for (const a of sheet.querySelectorAll("a[href]")) {
    const to = new URL(a.getAttribute("href"), file);
    if (a.getAttribute("href").startsWith("#") || !to.href.startsWith(base.href)) continue;
    a.href = to.pathname.endsWith(".md") ? `day.html?doc=${pathOf(to)}${to.hash}` : to.href;
  }
  sheet.querySelectorAll("pre code").forEach(addCopyButtons);
  for (const code of sheet.querySelectorAll("code.language-output")) code.parentElement.classList.add("output");
  for (const table of sheet.querySelectorAll("table")) {   // a wide table scrolls by itself, not the whole page
    const frame = document.createElement("div");
    frame.className = "scroll";
    frame.tabIndex = 0;
    table.replaceWith(frame);
    frame.append(table);
  }
  if (location.hash) document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView();
})();
