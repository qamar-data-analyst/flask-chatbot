// ======================================================
// File Name : script.js
// Purpose   : Send Message To Flask
// ======================================================

// Get Elements
const sendButton = document.getElementById("send-btn");
const userInput = document.getElementById("user-input");
const chatBox = document.getElementById("chat-box");


// Send Button Click
sendButton.addEventListener("click", async function () {

    // Get User Message
    const message = userInput.value;

    // Ignore Empty Message
    if (message.trim() === "") {
        return;
    }

    // Show User Message
    chatBox.innerHTML += `<p><b>You:</b> ${message}</p>`;

    // Send To Flask
    const response = await fetch("/chat", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: message
        })
    });

    // Convert JSON To JavaScript Object
    const data = await response.json();

    // Show Bot Response
    chatBox.innerHTML += `<p><b>Bot:</b> ${data.response}</p>`;

    // Clear Input
    userInput.value = "";
});