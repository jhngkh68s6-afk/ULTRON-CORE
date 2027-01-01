"use strict";
export function normalizeBaseUrl(value) {
  if (typeof value !== "string" || !value.trim()) return "";
  try {
    const url = new URL(value.trim());
    if (!["https:", "http:"].includes(url.protocol) || url.username || url.password || url.search || url.hash) return "";
    return url.toString().replace(/\/+$/, "").replace(/\/v1$/i, "") + "/v1";
  } catch { return ""; }
}
export class LocalOllamaProvider {
  constructor({ baseUrl, model, apiKey, fetchImpl = globalThis.fetch } = {}) {
    this.id = "ollama-local"; this.label = "Qwen local (OnDevice)";
    this.baseUrl = normalizeBaseUrl(baseUrl);
    this.model = typeof model === "string" ? model.trim() : "";
    this.apiKey = typeof apiKey === "string" ? apiKey : "";
    this.fetchImpl = fetchImpl;
  }
  isConfigured() { return Boolean(this.baseUrl && this.model && this.apiKey && typeof this.fetchImpl === "function"); }
  async isAvailable() { return this.isConfigured(); }
  async generate(messages, { signal } = {}) {
    if (!this.isConfigured()) throw new Error("Configura la URL, el modelo y la clave local de OnDevice.");
    const safeMessages = Array.isArray(messages) ? messages.filter(m => m && ["user","assistant","system"].includes(m.role) && typeof m.content === "string").slice(-30).map(m => ({role:m.role,content:m.content.slice(0,4000)})) : [];
    if (!safeMessages.length) throw new Error("No hay mensajes válidos para enviar.");
    let response;
    try {
      response = await this.fetchImpl(this.baseUrl + "/chat/completions", {
        method:"POST",
        headers:{"Content-Type":"application/json","Authorization":"Bearer " + this.apiKey},
        body:JSON.stringify({model:this.model,messages:safeMessages,stream:false}), signal
      });
    } catch (error) {
      if (error && error.name === "AbortError") throw error;
      throw new Error("No se pudo contactar con OnDevice. Comprueba que siga abierto, que el servidor esté activo y que Safari permita HTTPS/CORS.");
    }
    if (!response.ok) {
      const detail = await response.text().catch(() => "");
      const message = response.status === 401 || response.status === 403 ? "OnDevice rechazó la clave local. Vuelve a copiarla desde la app." : response.status === 404 ? "No se encontró /v1/chat/completions. Comprueba el modo Ollama/OpenAI compatible de OnDevice." : "OnDevice respondió con HTTP " + response.status + ".";
      throw new Error(detail ? message + " Detalle: " + detail.slice(0,180) : message);
    }
    const data = await response.json();
    const content = data && data.choices && data.choices[0] && data.choices[0].message && data.choices[0].message.content;
    if (typeof content !== "string" || !content.trim()) throw new Error("El servidor no devolvió texto en choices[0].message.content.");
    return content.trim().slice(0,12000);
  }
}
export class UnavailableProvider {
  constructor() { this.id="none"; this.label="Sin proveedor"; }
  async isAvailable() { return false; }
  async generate() { throw new Error("No hay ningún proveedor de IA configurado."); }
}
export function validateProvider(provider) {
  return Boolean(provider && typeof provider.isAvailable === "function" && typeof provider.generate === "function");
}
