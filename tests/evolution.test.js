import test from "node:test";
import assert from "node:assert/strict";
import { createProposal, loadProposals, saveProposals, exportProposals } from "../evolution.js";

function fakeStorage() {
  const data = new Map();
  return { getItem: key => data.get(key) ?? null, setItem: (key, value) => data.set(key, value) };
}

test("crea propuestas pendientes sin permitir ejecución", () => {
  const proposal = createProposal({ title: "Mejora", description: "Añadir validación", risk: "low" }, 123);
  assert.equal(proposal.status, "pending-review");
  assert.equal(proposal.executionAllowed, false);
  assert.equal(proposal.approvalRequired, true);
  assert.ok(proposal.protectedAreas.includes("secret-handling"));
});

test("rechaza propuestas sin contenido esencial", () => {
  assert.throws(() => createProposal({ title: "", description: "" }));
});

test("guarda, carga y exporta propuestas seguras", () => {
  const storage = fakeStorage();
  const proposal = createProposal({ title: "Prueba", description: "Validar almacenamiento" }, 5);
  assert.equal(saveProposals([proposal], storage), true);
  assert.deepEqual(loadProposals(storage), [proposal]);
  assert.equal(JSON.parse(exportProposals([proposal])).format, "ultron-proposals-v1");
});

test("maneja almacenamiento no disponible", () => {
  assert.deepEqual(loadProposals(undefined), []);
  assert.equal(saveProposals([], undefined), false);
});
