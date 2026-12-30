"use strict";

export function normalizeMessage(value) {
  if (typeof value !== "string") return "";
  return value.trim().replace(/\\s+/g, " ").slice(0, 4000);
}

export function classifyRequest(message) {
  const text = normalizeMessage(message).toLocaleLowerCase("es");
  if (!text) return "empty";
  if (/\\b(hola|buenas|hey|buenos días|buenas tardes|buenas noches)\\b/.test(text)) return "greeting";
  if (/\\b(ayuda|qué puedes hacer|que puedes hacer|funciones)\\b/.test(text)) return "help";
  return "unknown";
}

export function createOfflineReply(message) {
  const normalized = normalizeMessage(message);
  if (!normalized) return "Escribe un mensaje para que pueda responder.";
  switch (classifyRequest(normalized)) {
    case "greeting":
      return "Hola. Mi interfaz y núcleo básico están activos. Todavía no tengo conectado un modelo de IA, así que mis respuestas son limitadas.";
    case "help":
      return "Ahora puedo mantener esta conversación de forma básica, guardar el historial en este dispositivo y permitirte exportarlo o borrarlo. La conexión con un modelo y la automejora real aún no están disponibles.";
    default:
      return "He recibido tu mensaje, pero todavía no tengo un modelo de IA conectado para razonarlo. Puedo conservarlo en el historial local; no voy a inventar una respuesta.";
  }
}

export function createMessage(role, content, timestamp = Date.now()) {
  if (!["user", "assistant", "system"].includes(role)) throw new TypeError("Rol no válido.");
  const text = normalizeMessage(content);
  if (!text) throw new TypeError("El mensaje no puede estar vacío.");
  return { id: `${timestamp}-${Math.random().toString(36).slice(2, 9)}`, role, content: text, timestamp };
}
