"use strict";

const STORAGE_KEY = "ultron.v2.conversation";

function resolveStorage(storage) {
  if (storage) return storage;
  try { return globalThis.localStorage; } catch { return null; }
}
const MAX_MESSAGES = 200;

export function loadConversation(storage = globalThis.localStorage) {
  try {
    const raw = storage.getItem(STORAGE_KEY);
    if (!raw) return [];
    const value = JSON.parse(raw);
    if (!Array.isArray(value)) return [];
    return value.filter((item) =>
      item && ["user", "assistant"].includes(item.role) &&
      typeof item.content === "string" && typeof item.timestamp === "number"
    ).slice(-MAX_MESSAGES);
  } catch {
    return [];
  }
}

export function saveConversation(messages, storage = globalThis.localStorage) {
  if (!Array.isArray(messages)) throw new TypeError("El historial debe ser una lista.");
  const safe = messages.filter((item) =>
    item && ["user", "assistant"].includes(item.role) &&
    typeof item.content === "string" && typeof item.timestamp === "number"
  ).slice(-MAX_MESSAGES);
  try {
    storage.setItem(STORAGE_KEY, JSON.stringify(safe));
    return true;
  } catch {
    return false;
  }
}

export function clearConversation(storage = globalThis.localStorage) {
  try { storage.removeItem(STORAGE_KEY); return true; }
  catch { return false; }
}

export function exportConversation(messages) {
  return JSON.stringify({ format: "ultron-conversation-v1", exportedAt: new Date().toISOString(), messages }, null, 2);
}
