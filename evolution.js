"use strict";

const KEY = "ultron.v2.evolution-proposals";

function resolveStorage(storage) {
  if (storage) return storage;
  try { return globalThis.localStorage; } catch { return null; }
}
const MAX_PROPOSALS = 100;
const PROTECTED = ["safety-policy", "authentication", "secret-handling", "approval-gates", "sandbox-boundaries"];

export function createProposal(input, now = Date.now()) {
  const title = typeof input?.title === "string" ? input.title.trim().slice(0, 120) : "";
  const description = typeof input?.description === "string" ? input.description.trim().slice(0, 3000) : "";
  const benefit = typeof input?.benefit === "string" ? input.benefit.trim().slice(0, 500) : "";
  const risk = ["low", "medium", "high"].includes(input?.risk) ? input.risk : "medium";
  if (!title || !description) throw new TypeError("La propuesta necesita título y descripción.");
  return {
    id: `proposal-${now}-${Math.random().toString(36).slice(2, 8)}`,
    title, description, benefit, risk,
    status: "pending-review",
    createdAt: now,
    protectedAreas: [...PROTECTED],
    executionAllowed: false,
    approvalRequired: true
  };
}

export function loadProposals(storage) {
  try {
    storage = resolveStorage(storage);
    if (!storage) return [];
    const raw = storage.getItem(KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    if (!Array.isArray(parsed)) return [];
    return parsed.filter(item => item && typeof item.id === "string" &&
      typeof item.title === "string" && typeof item.description === "string" &&
      item.status === "pending-review" && item.executionAllowed === false
    ).slice(-MAX_PROPOSALS);
  } catch {
    return [];
  }
}

export function saveProposals(proposals, storage) {
  if (!Array.isArray(proposals)) throw new TypeError("Las propuestas deben ser una lista.");
  storage = resolveStorage(storage);
  if (!storage) return false;
  const safe = proposals.filter(item => item && item.status === "pending-review" &&
    item.executionAllowed === false && typeof item.title === "string" &&
    typeof item.description === "string").slice(-MAX_PROPOSALS);
  try { storage.setItem(KEY, JSON.stringify(safe)); return true; }
  catch { return false; }
}

export function exportProposals(proposals) {
  return JSON.stringify({ format: "ultron-proposals-v1", exportedAt: new Date().toISOString(), proposals }, null, 2);
}
