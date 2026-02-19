const API_BASE = 'http://localhost:5000';
function token() { return localStorage.getItem('token'); }
function ensureAuth() { if (!token()) window.location.href = 'login.html'; }
function logout() { localStorage.removeItem('token'); localStorage.removeItem('role'); window.location.href = 'index.html'; }
function parseToken() {
  const t = token(); if(!t) return {};
  const payload = t.split('.')[1]; try { return JSON.parse(atob(payload)); } catch { return {}; }
}
async function apiGet(path) {
  const res = await fetch(API_BASE + path, { headers: { 'Authorization': 'Bearer ' + token() } });
  if (!res.ok) return null; return res.json();
}
async function apiPost(path, data) {
  const res = await fetch(API_BASE + path, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'Authorization': 'Bearer ' + token() },
    body: JSON.stringify(data)
  });
  if (!res.ok) return null; return res.json();
}
