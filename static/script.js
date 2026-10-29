async function sendQuestion() {
    const input = document.getElementById("question");
    const chatBox = document.getElementById("chat-box");

    const question = input.value.trim();

    if (!question) {
        return;
    }

    // Show user's message
    const userMessage = document.createElement("div");
    userMessage.className = "message user-message";
    userMessage.textContent = question;
    chatBox.appendChild(userMessage);

    // Clear input
    input.value = "";

    // Show loading message
    const loadingMessage = document.createElement("div");
    loadingMessage.className = "message bot-message";
    loadingMessage.textContent = "Thinking...";
    chatBox.appendChild(loadingMessage);

    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const data = await response.json();

        // Remove loading message
        loadingMessage.remove();

        // Show bot response
        const botMessage = document.createElement("div");
        botMessage.className = "message bot-message";
        botMessage.textContent = data.answer;

        chatBox.appendChild(botMessage);

    } catch (error) {
        loadingMessage.textContent =
            "Sorry, something went wrong. Please try again.";
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}


// Press Enter to send
document.getElementById("question").addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendQuestion();
    }
});