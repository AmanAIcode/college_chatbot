document.getElementById("send-btn").addEventListener("click", sendMessage);
document.getElementById("theme-toggle").addEventListener("click", toggleTheme);
document.getElementById("user-input").addEventListener("keypress", function (e) {
    if (e.key === "Enter") sendMessage();
});

function toggleTheme() {
    document.body.classList.toggle("dark");
}

// Simple sanitizer to prevent XSS
function sanitize(text) {
    return text.replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function sendMessage() {
    let input = document.getElementById("user-input").value.trim();
    if (input === "") return;

    displayUserMessage(input);
    document.getElementById("user-input").value = "";

    showTypingAnimation();

    fetch("/get", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ msg: input })
    })
    .then(res => res.json())
    .then(data => {
        hideTypingAnimation();
        displayBotMessage(data.response);
    })
    .catch(() => {
        hideTypingAnimation();
        displayBotMessage("⚠️ Sorry, I am having trouble connecting to the server.");
    });
}

function displayUserMessage(msg) {
    let chat = document.getElementById("chat-window");
    chat.innerHTML += `
        <div class="message user-message">
            <div class="msg-text">${sanitize(msg)}</div>
            <img src="static/images/user.jpeg" class="icon">
        </div>
    `;
    chat.scrollTop = chat.scrollHeight;
}

function displayBotMessage(msg) {
    let chat = document.getElementById("chat-window");
    chat.innerHTML += `
        <div class="message bot-message">
            <img src="static/images/bot.jpeg" class="icon">
            <div class="msg-text">${sanitize(msg)}</div>
        </div>
    `;
    chat.scrollTop = chat.scrollHeight;
}

function showTypingAnimation() {
    let chat = document.getElementById("chat-window");
    if (document.getElementById("typing")) return; // prevents duplicates

    chat.innerHTML += `
        <div class="message bot-message" id="typing">
            <img src="static/images/bot.jpeg" class="icon">
            <div class="typing-dots"><span></span><span></span><span></span></div>
        </div>
    `;
    chat.scrollTop = chat.scrollHeight;
}

function hideTypingAnimation() {
    let typing = document.getElementById("typing");
    if (typing) typing.remove();
}
