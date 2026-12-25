for (const form of document.querySelectorAll(".bpw-practice__question")) {
	const checkButton = form.querySelector(".bpw-practice__check");
	const feedback = form.querySelector(".bpw-practice__feedback");
	const explanation = document.getElementById(form.dataset.explanation);

	form.addEventListener("submit", (event) => {
		event.preventDefault();
		const selected = form.querySelector('input[type="radio"]:checked');
		const isCorrect = selected.value === form.dataset.answer;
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
