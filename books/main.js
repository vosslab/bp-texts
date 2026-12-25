function setupPracticeQuestion(form) {
  const checkButton = form.querySelector(".bpw-practice__check");
  const feedback = form.querySelector(".bpw-practice__feedback");
  const explanationId = form.dataset.explanation;
  const answer = form.dataset.answer;
  const explanation = explanationId ? document.getElementById(explanationId) : null;

  if (checkButton === null || feedback === null || explanation === null || answer === undefined) {
    throw new Error("Practice question is missing required markup.");
  }

  form.addEventListener("submit", (event) => {
    event.preventDefault();

    const selected = form.querySelector('input[type="radio"]:checked');
    if (selected === null) {
      return;
    }

    const isCorrect = selected.value === answer;
    const result = isCorrect ? "Correct. " : "Not quite. ";
    const explanationCopy = explanation.cloneNode(true);
    explanationCopy.removeAttribute("id");
    feedback.replaceChildren(result, explanationCopy);
    feedback.dataset.state = isCorrect ? "correct" : "incorrect";
  });

  form.addEventListener("change", () => {
    feedback.textContent = "";
    delete feedback.dataset.state;
  });

  checkButton.hidden = false;
}

function main() {
  const forms = document.querySelectorAll(".bpw-practice__question");
  for (const form of forms) {
    setupPracticeQuestion(form);
  }
}

main();
