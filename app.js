"use strict";

import { createMessage, createOfflineReply, normalizeMessage } from "./core.js";
import { loadConversation, saveConversation, clearConversation, exportConversation } from "./memory.js";
import { UnavailableProvider, validateProvider } from "./providers.js";

const provider = new UnavailableProvider();
const messagesElement = document.querySelector("#messages");
const form = document.querySelector("#chat-form");
const input = document.querySelector("#message-input");
const notice = document.querySelector("#app-notice");
const state = document.querySelector("#connection-state");
const exportButton = document.querySelector("#export-button");
const clearButton = document.querySelector("#clear-button");

let messages = loadConversation();

function renderMessage(message) {
  const item = document.createElement("article");
  item.className = `message message-${message.role}`;
  const label = document.createElement("span");
  label.className = "message-label";
  label.textContent = message.role === "user" ? "TÚ" : "ULTRON · MODO BÁSICO";
  const content = document.createElement("p");
  content.textContent = message.content;
  item.append(label, content);
  messagesElement.append(item);
}

function renderAll() {
  messagesElement.replaceChildren();
  if (messages.length === 0) {
    const empty = document.createElement("p");
    empty.className = "empty-state";
    empty.textContent = "La conversación está vacía. Puedes empezar con un saludo.";
    messagesElement.append(empty);
  } else {
    messages.forEach(renderMessage);
  }
  messagesElement.scrollTop = messagesElement.scrollHeight;
}

function persist() {
  const saved = saveConversation(messages);
  notice.textContent = saved
    ? "Historial guardado en el almacenamiento local de este navegador."
    : "No se pudo guardar el historial. Puede que el almacenamiento esté lleno o bloqueado.";
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const content = normalizeMessage(input.value);
  if (!content) return;
  const userMessage = createMessage("user", content);
  messages.push(userMessage);
  if (messages.length > 200) messages = messages.slice(-200);
  renderAll();
  input.value = "";

  const reply = createOfflineReply(content);
  messages.push(createMessage("assistant", reply));
  if (messages.length > 200) messages = messages.slice(-200);
  renderAll();
  persist();
  input.focus();
});

exportButton.addEventListener("click", () => {
  const blob = new Blob([exportConversation(messages)], { type: "application/json;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "ultron-historial.json";
  document.body.append(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
  notice.textContent = "Se ha preparado la exportación del historial.";
});

clearButton.addEventListener("click", () => {
  if (!window.confirm("¿Quieres borrar todo el historial guardado en este navegador? Esta acción no se puede deshacer.")) return;
  messages = [];
  clearConversation();
  renderAll();
  notice.textContent = "Historial local borrado.";
});

if (!validateProvider(provider) || await provider.isAvailable()) {
  state.textContent = "REVISAR PROVEEDOR";
} else {
  state.textContent = "MODO LOCAL · SIN MOTOR IA";
}

renderAll();

if ("serviceWorker" in navigator && window.location.protocol === "https:") {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("./sw.js").catch(() => {
      notice.textContent = "La app funciona, pero no se pudo activar el modo sin conexión.";
    });
  });
}
