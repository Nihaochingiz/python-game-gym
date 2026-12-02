import {createEditor} from "/editor.bundle.js";

const el = (id) => document.getElementById(id);
const code = createEditor(el("code"), {onChange: edit, onRun: checkSolution});
const run = el("run");
const catalog = el("catalog");
const state = {
  tasks: [], modules: [], passed: new Set(), open: new Set(), current: null,
  active: null, request: 0, attemptRequest: 0, checking: null, drafts: new Map(),
};

async function api(path, options) {
  const response = await fetch(path, options);
  const data = await response.json();
  if (!response.ok) throw new Error(data.error);
  return data;
}

function post(task, action, source, keepalive = false) {
  const body = JSON.stringify({source});
  return api(`/api/tasks/${task}/${action}`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body,
    keepalive: keepalive && new TextEncoder().encode(body).length < 60_000,
  });
}

function make(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function inline(node, text) {
  for (const [index, part] of text.split("`").entries()) {
    node.append(index % 2 ? make("code", part) : document.createTextNode(part));
  }
}

function renderMarkdown(target, markdown) {
  const fragment = document.createDocumentFragment();
  let details = null;
  let block = null;
  for (const line of markdown.split("\n")) {
    if (line.startsWith("```")) {
      if (block === null) {
        block = [];
      } else {
        const pre = make("pre");
        pre.append(make("code", block.join("\n")));
        (details || fragment).append(pre);
        block = null;
      }
    } else if (block !== null) {
      block.push(line);
    } else if (line === "<details>") {
      details = make("details");
      fragment.append(details);
    } else if (line === "</details>") {
      details = null;
    } else if (details && line.startsWith("<summary>")) {
      details.append(make("summary", line.replace(/^<summary>|<\/summary>$/g, "")));
    } else if (line.trim()) {
      const heading = /^(#{1,3}) (.*)$/.exec(line);
      const node = make(heading ? (heading[1].length === 1 ? "h2" : `h${heading[1].length}`) : "p");
      inline(node, heading ? heading[2] : line);
      (details || fragment).append(node);
    }
  }
  target.replaceChildren(fragment);
}

function number(id) {
  return String(id).padStart(3, "0");
}

function drawCatalog() {
  const query = el("search").value.trim().toLocaleLowerCase("ru");
  const onlyUnsolved = el("unsolved").checked;
  const fragment = document.createDocumentFragment();
  let found = false;
  for (const [index, name] of state.modules.entries()) {
    const module = index + 1;
    const tasks = state.tasks.filter((task) => task.module === module);
    const matches = tasks.filter((task) => {
      const words = `${number(task.id)} ${task.game} ${task.title} ${name}`.toLocaleLowerCase("ru");
      return (!onlyUnsolved || !state.passed.has(task.id)) && query.split(/\s+/).every((word) => words.includes(word));
    });
    if (!matches.length) continue;
    found = true;
    const details = make("details");
    const completed = tasks.filter((task) => state.passed.has(task.id)).length;
    details.append(make("summary", `${name} · ${completed}/${tasks.length}`));
    details.open = Boolean(query) || state.open.has(module);
    details.addEventListener("toggle", () => {
      if (!el("search").value.trim() && details.isConnected) {
        if (details.open) state.open.add(module);
        else state.open.delete(module);
      }
    });
    for (const task of matches) {
      const link = make("a", undefined, "task-link");
      link.href = `#task-${number(task.id)}`;
      if (task.id === state.current) link.setAttribute("aria-current", "page");
      const label = make("span", task.title);
      if (state.passed.has(task.id)) {
        const done = make("span", "✓", "task-state");
        done.setAttribute("aria-label", "Решено");
        label.append(done);
      }
      link.append(make("span", number(task.id), "task-number"), label, make("span", task.game, "task-game"));
      details.append(link);
    }
    fragment.append(details);
  }
  if (!found) fragment.append(make("p", "Задачи не найдены.", "empty"));
  const top = catalog.scrollTop;
  catalog.replaceChildren(fragment);
  catalog.scrollTop = top;
  el("progress").max = state.tasks.length;
  el("progress").value = state.passed.size;
  el("progress-label").textContent = `${state.passed.size} из ${state.tasks.length} решено`;
}

function saveStatus(text, failed = false) {
  el("saved").textContent = text;
  el("saved").dataset.tone = failed ? "fail" : "";
}

function persist(draft, keepalive = false) {
  clearTimeout(draft.timer);
  if (!draft.dirty) return draft.pending;
  const source = draft.source;
  draft.dirty = false;
  draft.pending = draft.pending.catch(() => {}).then(async () => {
    try {
      await post(draft.task, "draft", source, keepalive);
      if (state.active?.id === draft.task && draft.source === source && !draft.dirty) {
        saveStatus("Черновик сохранён");
      }
    } catch (error) {
      if (draft.source === source) draft.dirty = true;
      if (state.active?.id === draft.task) saveStatus(error.message || "Ошибка сохранения", true);
      throw error;
    }
  });
  draft.pending.catch(() => {});
  return draft.pending;
}

function edit(source) {
  if (!state.active) return;
  const draft = state.drafts.get(state.active.id);
  draft.source = source;
  draft.dirty = true;
  saveStatus("Сохранение…");
  clearTimeout(draft.timer);
  draft.timer = setTimeout(() => persist(draft), 350);
}

function result(text, status = "", tone = "") {
  el("output").textContent = text;
  el("result-status").textContent = status;
  el("result-status").dataset.tone = tone;
  document.querySelector(".attempt-tools")?.remove();
}

function showAttempt(attempt, allowRestore = false) {
  if (!attempt) return result("Здесь появится вывод тестов.");
  result(attempt.output || "Тесты завершились без вывода.", attempt.passed ? "Пройдено" : "Есть ошибки",
    attempt.passed ? "pass" : "fail");
  if (allowRestore) {
    const tools = make("div", undefined, "attempt-tools");
    const button = make("button", `Загрузить код попытки №${attempt.id}`, "quiet");
    button.addEventListener("click", () => {
      if (code.getValue() !== attempt.source && !window.confirm("Заменить текущий черновик кодом этой попытки?")) return;
      code.replace(attempt.source);
      code.focus();
    });
    tools.append(button);
    el("results").append(tools);
  }
}

function tabs(which, focus = false) {
  for (const key of ["results", "history"]) {
    const selected = key === which;
    const tab = el(`${key}-tab`);
    tab.setAttribute("aria-selected", selected);
    tab.tabIndex = selected ? 0 : -1;
    el(key).hidden = !selected;
    if (selected && focus) tab.focus();
  }
}

function drawHistory(history) {
  el("history").replaceChildren();
  if (!history.length) el("history").append(make("p", "У этой задачи пока нет попыток.", "empty"));
  for (const attempt of history) {
    const date = new Date(attempt.submitted_at).toLocaleString("ru-RU", {dateStyle: "short", timeStyle: "short"});
    const button = make("button", undefined, "quiet attempt");
    button.append(make("span", `№${attempt.id} · ${attempt.passed ? "Пройдено" : "Есть ошибки"}`), make("span", date));
    button.addEventListener("click", async () => {
      const id = state.active.id;
      const request = ++state.attemptRequest;
      try {
        const details = await api(`/api/tasks/${id}/attempts/${attempt.id}`);
        if (state.active?.id !== id || request !== state.attemptRequest) return;
        tabs("results", true);
        showAttempt(details, true);
      } catch (error) {
        if (state.active?.id !== id || request !== state.attemptRequest) return;
        tabs("results", true);
        result(error.message, "Ошибка", "fail");
      }
    });
    el("history").append(button);
  }
}

function buttons() {
  const task = state.active;
  run.disabled = !task || state.checking !== null;
  run.textContent = task && state.checking === task.id ? "Проверка…" : "Запустить тесты";
  code.setDisabled(!task);
  el("lesson").disabled = !task;
  el("previous").disabled = !task || task.id === 1;
  el("next").disabled = !task || task.id === state.tasks.length;
}

async function openTask(id, focus = false) {
  const summary = state.tasks.find((task) => task.id === id);
  if (!summary) return;
  const previous = state.drafts.get(state.active?.id);
  if (previous) persist(previous);
  const request = ++state.request;
  state.attemptRequest++;
  state.current = id;
  state.active = null;
  state.open.add(summary.module);
  drawCatalog();
  buttons();
  el("module").textContent = state.modules[summary.module - 1];
  el("game").textContent = summary.game;
  el("title").textContent = `${number(id)}. ${summary.title}`;
  el("condition").textContent = "Загрузка условия…";
  code.load("");
  saveStatus("Python 3.12");
  tabs("results");
  drawHistory([]);
  result("Здесь появится вывод тестов.");
  if (focus) el("title").focus();
  try {
    const task = await api(`/api/tasks/${id}`);
    if (request !== state.request) return;
    state.active = task;
    const raw = task.markdown.split("\n").filter((line) => !line.startsWith("Заполните заготовку "));
    renderMarkdown(el("condition"), raw.slice(raw.findIndex((line) => line.startsWith("## "))).join("\n"));
    let draft = state.drafts.get(id);
    if (!draft) {
      draft = {task: id, source: task.source, dirty: false, pending: Promise.resolve()};
      state.drafts.set(id, draft);
    }
    code.load(draft.source);
    if (draft.dirty) saveStatus("Изменения ожидают сохранения");
    else if (task.draft) saveStatus("Черновик сохранён");
    else if (task.latest) saveStatus("Код последней попытки");
    showAttempt(task.latest);
    drawHistory(task.history);
    buttons();
  } catch (error) {
    if (request === state.request) el("condition").textContent = error.message || "Ошибка загрузки задачи.";
  }
}

async function checkSolution() {
  const task = state.active;
  if (!task || state.checking !== null) return;
  const draft = state.drafts.get(task.id);
  const source = code.getValue();
  state.checking = task.id;
  state.attemptRequest++;
  buttons();
  tabs("results");
  result("Запускаем тесты…", "Проверка");
  try {
    await persist(draft);
    const attempt = await post(task.id, "check", source);
    task.history.unshift(attempt);
    task.latest = attempt;
    if (attempt.passed) state.passed.add(task.id);
    drawCatalog();
    if (state.active?.id === task.id) {
      state.active.history = task.history;
      state.active.latest = attempt;
      showAttempt(attempt);
      drawHistory(task.history);
    }
  } catch (error) {
    if (state.active?.id === task.id) result(error.message, "Ошибка запуска", "fail");
  } finally {
    state.checking = null;
    buttons();
  }
}

function route(focus = false) {
  const id = Number(/^#task-(\d+)$/.exec(location.hash)?.[1]);
  const first = state.tasks.find((task) => !state.passed.has(task.id)) || state.tasks[0];
  openTask(state.tasks.some((task) => task.id === id) ? id : first.id, focus);
}

run.addEventListener("click", checkSolution);
el("search").addEventListener("input", drawCatalog);
el("unsolved").addEventListener("change", drawCatalog);
el("previous").addEventListener("click", () => { location.hash = `task-${number(state.active.id - 1)}`; });
el("next").addEventListener("click", () => { location.hash = `task-${number(state.active.id + 1)}`; });
el("lesson").addEventListener("click", async () => {
  if (!state.active) return;
  el("lesson-dialog").showModal();
  el("lesson-content").textContent = "Загрузка…";
  try {
    const lesson = await api(`/api/lessons/${state.active.module}`);
    renderMarkdown(el("lesson-content"), lesson.markdown);
  } catch (error) {
    el("lesson-content").textContent = error.message;
  }
});
for (const tab of ["results", "history"]) {
  el(`${tab}-tab`).addEventListener("click", () => tabs(tab));
  el(`${tab}-tab`).addEventListener("keydown", (event) => {
    if (!["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key)) return;
    event.preventDefault();
    tabs(event.key === "Home" ? "results" : event.key === "End" ? "history" :
      tab === "history" ? "results" : "history", true);
  });
}
window.addEventListener("hashchange", () => route(true));
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "hidden") {
    for (const draft of state.drafts.values()) persist(draft, true);
  }
});

api("/api/catalog").then((data) => {
  Object.assign(state, data, {passed: new Set(data.passed)});
  route();
}).catch((error) => { el("title").textContent = error.message || "Не удалось загрузить задачник."; });
