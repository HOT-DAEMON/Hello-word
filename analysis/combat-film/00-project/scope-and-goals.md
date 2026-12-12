# Scope and goals

## Mission
Produce a source-grounded reverse-engineering record of the supplied combat short film, split into short clips. The record must preserve enough detail to understand documented scenes without replaying the source.

## Deliverables
- A sequence map connecting every clip and scene.
- A shot-by-shot account of framing, camera behavior, and editing.
- An atomic event ledger for every visible action and reaction.
- Spatial, temporal, kinematic, effects, lighting, and continuity descriptions.
- A reusable motion/effects vocabulary.
- Engine-facing requirements and deterministic validation scenarios.

## Non-goals
- Plot summary in place of visual analysis.
- Unsupported claims about hidden 3D coordinates, exact forces, lens focal lengths, or authorial intent.
- Prematurely prescribing implementation before the visual behavior is documented.

## Analysis principles
1. Whole-scene view first; details second; whole-scene verification last.
2. Preserve chronology and causal relationships.
3. Distinguish what is visible from what is inferred.
4. Describe both primary action and secondary response.
5. Record uncertainty explicitly.
6. Derive engine requirements from repeated or important observed behavior, not from assumptions.
