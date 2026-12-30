"use strict";

const STORAGE_KEY = "ultron.v2.conversation";

function resolveStorage(storage) {
  if (storage) return storage;
  try { return globalThis.localStorage; } catch { return null; }
}
const MAX_MESSAGES = 200;

export function loadConversation(storage) {
  try {
    storage = resolveStorage(storage);
    if (!storage) return [];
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

export function saveConversation(messages, storage) {
  if (!Array.isArray(messages)) throw new TypeError("El historial debe ser una lista.");
  storage = resolveStorage(storage);
  if (!storage) return false;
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

export function clearConversation(storage) {
  try { storage = resolveStorage(storage); if (!storage) return false; storage.removeItem(STORAGE_KEY); return true; }
  catch { return false; }
}

export function exportConversation(messages) {
  return JSON.stringify({ format: "ultron-conversation-v1", exportedAt: new Date().toISOString(), messages }, null, 2);
}
