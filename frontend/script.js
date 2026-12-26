
const API_URL = "https://47s8s1f05g.execute-api.us-east-1.amazonaws.com/ask";

const form = document.getElementById("question-form");
const questionInput = document.getElementById("question-input");
const sendButton = form.querySelector("button[type='submit']");

const loading = document.getElementById("loading");
const result = document.getElementById("result");
const answer = document.getElementById("answer");
const category = document.getElementById("category");
const source = document.getElementById("source");
const confidence = document.getElementById("confidence");

const errorMessage = document.getElementById("error-message");
const topResults = document.getElementById("top-results");
const topResultsList = document.getElementById("top-results-list");

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove("hidden");
}

function clearResults() {
    result.classList.add("hidden");
    errorMessage.classList.add("hidden");
    topResults.classList.add("hidden");
    topResultsList.replaceChildren();
}

function displayTopResults(items) {
    topResultsList.replaceChildren();

    if (!Array.isArray(items) || items.length === 0) {
        topResults.classList.add("hidden");
        return;
    }

    items.forEach((item) => {
        const listItem = document.createElement("li");
        listItem.textContent =
            `${item.question} (Score: ${Number(item.score).toFixed(3)})`;
        topResultsList.appendChild(listItem);
    });

    topResults.classList.remove("hidden");
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const question = questionInput.value.trim();

    clearResults();

    if (!question) {
        showError("Please enter a question.");
        return;
    }

    if (question.length > 500) {
        showError("Your question must not exceed 500 characters.");
        return;
    }

    loading.classList.remove("hidden");
    sendButton.disabled = true;

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.message || data.error || "Unable to process your question."
            );
        }

        if (data.status === "success") {
            answer.textContent = data.answer || "No answer available.";
            category.textContent = data.category || "N/A";
            source.textContent = data.source_reference || "N/A";

            const score = Number(data.confidence);
            confidence.textContent = Number.isFinite(score)
                ? `${(score * 100).toFixed(1)}%`
                : "N/A";

            result.classList.remove("hidden");
        } else if (data.status === "rejected") {
            showError(
                data.message || "Sorry, I could not find a sufficiently relevant answer."
            );
        } else {
            showError("The chatbot returned an unexpected response.");
        }

        displayTopResults(data.top_results);

    } catch (error) {
        console.error("Chatbot request failed:", error);
        showError(
            "Unable to connect to the chatbot. Please check your connection and try again."
        );
    } finally {
        loading.classList.add("hidden");
        sendButton.disabled = false;
    }
});
