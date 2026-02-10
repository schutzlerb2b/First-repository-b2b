// ── State ────────────────────────────────────────────────────────
let currentStep = 0;
const answers = {};
const slides = document.querySelectorAll(".question-slide");
const totalSteps = slides.length;

// ── DOM refs ────────────────────────────────────────────────────
const introEl = document.getElementById("intro");
const quizEl = document.getElementById("quiz");
const loadingEl = document.getElementById("loading");
const resultEl = document.getElementById("result");
const progressFill = document.getElementById("progress-fill");
const stepCounter = document.getElementById("step-counter");
const backBtn = document.getElementById("back-btn");
const nextBtn = document.getElementById("next-btn");

// ── Option-button click handler (select answers) ────────────────
document.querySelectorAll(".option-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    const name = btn.dataset.name;
    const value = btn.dataset.value;
    answers[name] = value;

    // Highlight selected
    btn.closest(".options-grid").querySelectorAll(".option-btn").forEach((b) => {
      b.classList.remove("selected");
    });
    btn.classList.add("selected");
  });
});

// ── Navigation ──────────────────────────────────────────────────
function showStep(index) {
  slides.forEach((s) => s.classList.add("hidden"));
  slides[index].classList.remove("hidden");

  const pct = ((index + 1) / totalSteps) * 100;
  progressFill.style.width = pct + "%";
  stepCounter.textContent = `Question ${index + 1} of ${totalSteps}`;

  backBtn.classList.toggle("hidden", index === 0);
  nextBtn.textContent = index === totalSteps - 1 ? "See My Tea" : "Next";
}

function startQuiz() {
  introEl.classList.add("hidden");
  quizEl.classList.remove("hidden");
  showStep(0);
}

function currentSlide() {
  return slides[currentStep];
}

function currentAnswer() {
  const slide = currentSlide();
  const textInput = slide.querySelector(".text-input");
  if (textInput) {
    return textInput.value.trim();
  }
  const selected = slide.querySelector(".option-btn.selected");
  return selected ? selected.dataset.value : null;
}

function currentName() {
  const slide = currentSlide();
  const textInput = slide.querySelector(".text-input");
  if (textInput) return textInput.name;
  const btn = slide.querySelector(".option-btn");
  return btn ? btn.dataset.name : null;
}

function nextStep() {
  const answer = currentAnswer();
  const name = currentName();

  if (!answer) {
    // Gentle nudge — shake the slide briefly
    currentSlide().style.animation = "none";
    void currentSlide().offsetHeight; // reflow
    currentSlide().style.animation = "shake .3s ease";
    return;
  }

  answers[name] = answer;

  if (currentStep < totalSteps - 1) {
    currentStep++;
    showStep(currentStep);
  } else {
    submitQuiz();
  }
}

function prevStep() {
  if (currentStep > 0) {
    currentStep--;
    showStep(currentStep);
  }
}

// ── Submit & reveal ─────────────────────────────────────────────
async function submitQuiz() {
  quizEl.classList.add("hidden");
  loadingEl.classList.remove("hidden");

  try {
    const res = await fetch("/submit", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(answers),
    });
    const tea = await res.json();

    // Brief pause for dramatic effect
    await new Promise((r) => setTimeout(r, 1500));

    document.getElementById("result-emoji").textContent = tea.emoji;
    document.getElementById("result-name").textContent = tea.name;
    document.getElementById("result-tagline").textContent = tea.tagline;
    document.getElementById("result-description").textContent = tea.description;

    // Tint the card border with the tea's colour
    resultEl.style.borderTop = `4px solid ${tea.color}`;

    loadingEl.classList.add("hidden");
    resultEl.classList.remove("hidden");
  } catch (err) {
    console.error("Submission failed:", err);
    loadingEl.classList.add("hidden");
    quizEl.classList.remove("hidden");
    alert("Something went wrong — please try again.");
  }
}

function restart() {
  // Reset state
  Object.keys(answers).forEach((k) => delete answers[k]);
  currentStep = 0;

  // Clear selections
  document.querySelectorAll(".option-btn.selected").forEach((b) => {
    b.classList.remove("selected");
  });
  document.querySelectorAll(".text-input").forEach((i) => {
    i.value = "";
  });

  resultEl.classList.add("hidden");
  introEl.classList.remove("hidden");
}
