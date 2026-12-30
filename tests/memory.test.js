import test from "node:test";
import assert from "node:assert/strict";
import { loadConversation, saveConversation, clearConversation, exportConversation } from "../memory.js";

function fakeStorage() {
  const data = new Map();
  return {
    getItem: (key) => data.get(key) ?? null,
    setItem: (key, value) => data.set(key, value),
    removeItem: (key) => data.delete(key)
  };
}

test("guarda y recupera solo mensajes válidos", () => {
  const storage = fakeStorage();
  const messages = [{ role: "user", content: "hola", timestamp: 1 }, { role: "system", content: "x", timestamp: 2 }];
  assert.equal(saveConversation(messages, storage), true);
  assert.deepEqual(loadConversation(storage), [messages[0]]);
});

test("recuperación segura ante JSON corrupto", () => {
  const storage = fakeStorage();
  storage.setItem("ultron.v2.conversation", "{bad");
  assert.deepEqual(loadConversation(storage), []);
});

test("borra el historial y exporta un formato identificado", () => {
  const storage = fakeStorage();
  saveConversation([{ role: "user", content: "hola", timestamp: 1 }], storage);
  assert.equal(clearConversation(storage), true);
  assert.deepEqual(loadConversation(storage), []);
  assert.equal(JSON.parse(exportConversation([])).format, "ultron-conversation-v1");
});

test("maneja almacenamiento no disponible sin romper la app", () => {
  assert.deepEqual(loadConversation(undefined), []);
  assert.equal(saveConversation([], undefined), false);
  assert.equal(clearConversation(undefined), false);
});
