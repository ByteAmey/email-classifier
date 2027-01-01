const emailText = document.getElementById("email-text");
const checkButton = document.getElementById("check-button");
const clearButton = document.getElementById("clear-button");
const result = document.getElementById("result");

function showResult(message, style) {
    result.textContent = message;
    result.className = style;
}

async function checkEmail() {
    const text = emailText.value.trim();

    if (text === "") {
        showResult("Please type an email first.", "");
        return;
    }

    checkButton.disabled = true;
    showResult("Checking...", "");

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text: text })
        });

        if (!response.ok) {
            throw new Error("Server error");
        }

        const data = await response.json();

        if (data.label === "Spam") {
            showResult("Spam mail (" + data.confidence + "% sure)", "spam");
        } else {
            showResult("Ham mail, not spam (" + data.confidence + "% sure)", "ham");
        }
    } catch (error) {
        showResult("Could not get a result. Check that the server is running.", "");
    }

    checkButton.disabled = false;
}

checkButton.addEventListener("click", checkEmail);

clearButton.addEventListener("click", function () {
    emailText.value = "";
    showResult("", "");
});