// Paste your API address between the quotes (Part D gives it to you).
const API_URL = "https://1yyrgsj354.execute-api.eu-north-1.amazonaws.com/count";

const counter = document.getElementById("visitor-count");

fetch(API_URL)
  .then((response) => {
    if (!response.ok) throw new Error("API returned " + response.status);
    return response.json();
  })
  .then((data) => { counter.textContent = data.count; })
  .catch((error) => {
    counter.textContent = "unavailable";
    console.error("Visitor counter failed:", error);
  });
