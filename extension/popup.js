document.getElementById('scanBtn').addEventListener('click', async () => {
    const resultBox = document.getElementById('result-box');
    resultBox.style.display = "block";
    resultBox.innerText = "Analyzing page...";
    resultBox.style.background = "#e9ecef";
    resultBox.style.color = "#495057";

    // Grab the current open tab's link
    let [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    
    if (!tab || !tab.url) {
        resultBox.innerText = "Cannot scan this page.";
        return;
    }

    try {
        // Post the link to your running FastAPI server
        const response = await fetch('http://127.0.0.1:8000/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url: tab.url })
        });

        const data = await response.json();

        // Show the results from the AI model
        resultBox.innerText = `Result: ${data.classification}\nSpeed: ${data.latency_ms}ms`;
        
        if (data.classification === "Malicious") {
            resultBox.style.background = "#f8d7da";
            resultBox.style.color = "#721c24";
        } else {
            resultBox.style.background = "#d4edda";
            resultBox.style.color = "#155724";
        }
    } catch (error) {
        resultBox.innerText = "Error: Check your FastAPI server!";
        resultBox.style.background = "#fff3cd";
        resultBox.style.color = "#856404";
    }
});