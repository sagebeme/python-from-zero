// The home page: the list of days, the button that goes on where you stopped, and the kanga.
(function () {
  const { phases, days } = window.COURSE;
  const { isDone, escape } = window.Shared;
  const inline = (text) => escape(text).replace(/`([^`]+)`/g, "<code>$1</code>");

  const doneIn = (list) => list.filter((d) => isDone(d.day)).length;
  const next = days.find((d) => !isDone(d.day));
  const start = next ? next.phase : 7;

  document.getElementById("days").innerHTML = phases.map((p) => `
    <details class="phase" id="phase-${p.phase}"${p.phase === start ? " open" : ""}>
      <summary><span class="wrap"><h2>${p.phase}. ${escape(p.title)}</h2><span>Days ${p.first} to ${p.last}</span>
        <span>${doneIn(days.filter((d) => d.phase === p.phase))} of ${p.last - p.first + 1} done</span></span></summary>
      <div class="wrap"><div class="about"><p>You learn ${inline(p.learn)}.</p><p>It ends with ${inline(p.ends)}.</p>
        <p><a href="day.html?doc=${p.dir}/README.md">About this phase</a></p></div>
      <ol class="days">${days.filter((d) => d.phase === p.phase).map((d) => `
        <li><span class="n">${d.day}</span><a href="day.html?d=${d.day}">${escape(d.title)}</a>
          ${isDone(d.day) ? '<span class="ok">Done</span>' : "<span></span>"}<span class="what">${inline(d.teaches)}</span></li>`).join("")}
      </ol></div></details>`).join("");

  function openAsked() {   // a link to #phase-3 opens Phase 3
    const asked = /^#phase-\d$/.test(location.hash) && document.querySelector(location.hash);
    if (!asked) return;
    asked.open = true;
    asked.scrollIntoView();
  }
  addEventListener("hashchange", openAsked);
  openAsked();

  const done = doneIn(days);
  const go = document.getElementById("go");
  if (done) {
    go.textContent = next ? `Go on with Day ${next.day}` : "Read the last day again";
    go.href = `day.html?d=${next ? next.day : days.length}`;
    document.getElementById("sofar").textContent = `${done} of ${days.length} days done.`;
  }

  // The kanga: a motif for each day. Its caption names the day under the mouse or the keyboard's focus.
  const motifs = document.getElementById("motifs");
  const caption = document.getElementById("caption");
  motifs.innerHTML = days.map((d) => {
    const state = isDone(d.day) ? "done" : d === next ? "now" : "";
    return `<li class="${state}"><a href="day.html?d=${d.day}" data-day="${d.day}" aria-label="Day ${d.day}: ${escape(d.title)}${
      state === "done" ? ", done" : ""}"><svg><use href="#korosho"/></svg></a></li>`;
  }).join("");
  const usual = "A saying is printed on every kanga. This one means: little by little fills the measure. Each shape is a day, and it fills with colour when you've done it.";
  const name = (event) => {
    const link = event.target.closest?.("a");
    const day = link && days[link.dataset.day - 1];
    caption.textContent = day && event.type !== "mouseleave" ? `Day ${day.day}: ${day.title}` : usual;
  };
  for (const type of ["mouseover", "focusin", "mouseleave"]) motifs.addEventListener(type, name);
  motifs.addEventListener("focusout", () => { caption.textContent = usual; });
  caption.textContent = usual;

  // One short program for each phase. They're in samples.js.
  const samples = window.SAMPLES;
  const steps = document.getElementById("steps");
  steps.insertAdjacentHTML("beforeend", phases.map((p) => `
    <label><input class="vh" type="radio" name="phase" value="${p.phase}"><span>${p.phase}</span></label>`).join(""));
  function show(n) {
    const sample = samples[n - 1];
    steps.elements[n - 1].checked = true;
    document.getElementById("says").innerHTML = `<b>After Phase ${n}, Day ${phases[n - 1].last}.</b> ${sample.says}`;
    document.getElementById("code").textContent = sample.code;
    document.getElementById("out").textContent = sample.out;
  }
  steps.addEventListener("change", (event) => show(Number(event.target.value)));
  show(1);
})();
