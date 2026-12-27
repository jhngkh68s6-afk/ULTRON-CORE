# Duration parser skill

## Purpose
Convert a small, explicit subset of Spanish duration expressions into seconds.

## Contract
Input: `{"text": string}`
Output on success: `{"ok": true, "seconds": integer}`
Output on unsupported input: `{"ok": false, "error": "unsupported_duration"}`

## Supported examples
- `"3 segundos"` → 3
- `"2 minutos"` → 120
- `"1 hora"` → 3600

This is a baseline example skill, not evidence that ULTRON can generate or improve code autonomously.
