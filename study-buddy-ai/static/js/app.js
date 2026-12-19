const actions = {
  ask: { endpoint: "ask", input: "question", output: "answer", payload: value => ({ question: value }), empty: "Enter a question to get started." },
  summarize: { endpoint: "summarize", input: "notes", output: "summary", payload: value => ({ notes: value }), empty: "Paste your notes before summarizing." },
  quiz: { endpoint: "quiz", input: "topic", output: "quiz-result", payload: value => ({ topic: value }), empty: "Enter a topic for your quiz." },
  solve: { endpoint: "solve", input: "doubt-question", output: "solution", payload: value => ({ question: value }), empty: "Describe the doubt you want to solve." }
};

async function requestJSON(endpoint, payload) {
  const response = await fetch(`/api/${endpoint}`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "Accept": "application/json" },
    body: JSON.stringify(payload)
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.error || `Request failed (${response.status}).`);
  return data;
}

function showResult(element, message, isError = false) {
  element.textContent = message;
  element.classList.add("visible");
  element.classList.toggle("error", isError);
}

async function runAction(name, button) {
  const action = actions[name];
  const input = document.getElementById(action.input);
  const result = document.getElementById(action.output);
  const value = input.value.trim();
  if (!value) return showResult(result, action.empty, true);

  const original = button.innerHTML;
  button.disabled = true;
  button.textContent = "Working on it…";
  showResult(result, "StudyBuddy is preparing your response. This may take a moment.");
  try {
    const data = await requestJSON(action.endpoint, action.payload(value));
    showResult(result, data[action.output] || "No response was returned.");
  } catch (error) {
    showResult(result, error.message, true);
  } finally {
    button.disabled = false;
    button.innerHTML = original;
  }
}

async function buildPlan(button) {
  const subjects = document.getElementById("subjects").value.split(",").map(s => s.trim()).filter(Boolean);
  const hours = Number(document.getElementById("hours").value);
  const result = document.getElementById("plan-result");
  if (!subjects.length || !Number.isFinite(hours) || hours <= 0) {
    return showResult(result, "Enter at least one subject and a valid number of study hours.", true);
  }
  const original = button.innerHTML;
  button.disabled = true;
  button.textContent = "Building your plan…";
  showResult(result, "Organising your study time…");
  try {
    const data = await requestJSON("plan", { subjects, hours });
    const lines = data.plan.map((item, index) => `${String(index + 1).padStart(2, "0")}  ${item.subject}  —  ${item.hours} hours`);
    showResult(result, `YOUR STUDY ALLOCATION\n\n${lines.join("\n")}\n\nTotal planned time: ${data.plan.reduce((sum, item) => sum + item.hours, 0).toFixed(2)} hours`);
  } catch (error) {
    showResult(result, error.message, true);
  } finally {
    button.disabled = false;
    button.innerHTML = original;
  }
}

document.querySelectorAll("[data-action]").forEach(button => {
  button.addEventListener("click", () => {
    if (button.dataset.action === "plan") buildPlan(button);
    else runAction(button.dataset.action, button);
  });
});

document.querySelectorAll("textarea, input").forEach(field => {
  field.addEventListener("keydown", event => {
    if (event.key === "Enter" && (event.ctrlKey || event.metaKey) && field.tagName === "TEXTAREA") {
      const card = field.closest(".tool-card");
      card?.querySelector(".primary-btn")?.click();
    }
  });
});
