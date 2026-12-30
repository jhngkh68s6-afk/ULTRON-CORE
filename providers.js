"use strict";

/**
 * Provider contract: id, label, async isAvailable(), async generate(messages).
 * No real provider is enabled by default. Never place provider secrets in this client.
 */
export class UnavailableProvider {
  constructor() {
    this.id = "none";
    this.label = "Sin proveedor";
  }
  async isAvailable() { return false; }
  async generate() {
    throw new Error("No hay ningún proveedor de IA configurado.");
  }
}

export function validateProvider(provider) {
  return Boolean(provider && typeof provider.isAvailable === "function" && typeof provider.generate === "function");
}
