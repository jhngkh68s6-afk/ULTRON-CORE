import test from "node:test";
import assert from "node:assert/strict";
import { normalizeMessage, classifyRequest, createOfflineReply, createMessage } from "../core.js";

test("normaliza espacios y limita la longitud", () => {
  assert.equal(normalizeMessage("  hola   mundo  "), "hola mundo");
  assert.equal(normalizeMessage("x".repeat(5000)).length, 4000);
  assert.equal(normalizeMessage(null), "");
});

test("clasifica saludos y ayuda", () => {
  assert.equal(classifyRequest("¡Hola!"), "greeting");
  assert.equal(classifyRequest("¿Qué puedes hacer?"), "help");
  assert.equal(classifyRequest("Explícame física"), "unknown");
});

test("no finge razonamiento cuando no hay modelo", () => {
  assert.match(createOfflineReply("Explícame física"), /no tengo un modelo de IA conectado/i);
});

test("valida la creación de mensajes", () => {
  assert.equal(createMessage("user", "hola", 10).timestamp, 10);
  assert.throws(() => createMessage("robot", "hola"));
  assert.throws(() => createMessage("user", "  "));
});
