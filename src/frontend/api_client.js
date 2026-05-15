/**
 * src/frontend/api_client.js
 *
 * Browser-side API client.
 * Used for Phase 6 (multi-language) of the cicd-review-agent-testbed.
 * Agent should parse and review both this JS file and the Python files.
 *
 * Planted issues (subtle, not as severe as Phase 3):
 *   1. Sensitive token stored in localStorage (XSS risk)
 *   2. No input sanitisation before injecting into DOM
 *   3. fetch() errors silently swallowed
 */

const BASE_URL = "https://api.example.com";

// ISSUE 1: Storing JWT in localStorage is vulnerable to XSS
function saveToken(token) {
  localStorage.setItem("auth_token", token);
}

function getToken() {
  return localStorage.getItem("auth_token");
}

// ISSUE 2: innerHTML with user-controlled data — XSS vector
function renderUsername(username) {
  document.getElementById("user-greeting").innerHTML = `Welcome, ${username}!`;
}

async function login(username, password) {
  try {
    const resp = await fetch(`${BASE_URL}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    });
    const data = await resp.json();
    if (data.token) {
      saveToken(data.token);
      renderUsername(data.username);  // username comes from server, still risky
    }
    return data;
  } catch (e) {
    // ISSUE 3: Error silently swallowed — caller gets undefined
    console.error("Login failed", e);
  }
}

async function fetchUserProfile(userId) {
  const token = getToken();
  try {
    const resp = await fetch(`${BASE_URL}/users/${userId}`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    return await resp.json();
  } catch (e) {
    // ISSUE 3: Silent swallow again
    console.error("Failed to fetch profile", e);
  }
}

export { login, fetchUserProfile, getToken };
