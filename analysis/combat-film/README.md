# Combat Film Analysis — Visual-Engine-OS

This directory contains a frame-grounded, production-oriented reverse-engineering record of a short combat film split into short scene clips.

## Core objective

The documentation must preserve enough observable visual, temporal, spatial, cinematic, and motion information that a reader can understand and reconstruct the scene logic without reopening the source clip. It is not a plot summary.

## Evidence and precision rules

- Every observation is anchored to a clip ID and a timestamp or frame interval.
- Separate **OBSERVED**, **MEASURED/ESTIMATED**, **INFERRED**, **HYPOTHESIS**, and **UNKNOWN**.
- Never invent exact world coordinates, camera parameters, frame rate, force, velocity, or easing curves when the footage does not expose them.
- Record uncertainty and the visual evidence supporting each estimate.
- Preserve both the full-scene reading and close-up/element-level readings.
- Do not omit negative space, anticipation, follow-through, holds, secondary motion, occlusion, off-screen action, or transitions.
- A scene is not considered documented until its temporal events, spatial relationships, shot grammar, effects, and continuity links have been reviewed.

## Directory architecture

```text
analysis/combat-film/
├── README.md
├── 00-project/
│   ├── scope-and-goals.md
│   ├── source-inventory.md
│   ├── glossary.md
│   └── evidence-and-confidence-rules.md
├── 01-sequence-map/
│   ├── sequence-index.md
│   ├── global-timeline.md
│   └── continuity-map.md
├── 02-scenes/
│   └── SCENE-000/
│       ├── scene-overview.md
│       ├── shot-breakdown.md
│       ├── atomic-events.md
│       ├── spatial-layout.md
│       ├── motion-and-timing.md
│       ├── camera-and-editing.md
│       ├── effects-and-rendering.md
│       ├── continuity-and-relations.md
│       ├── frame-ledger.md
│       └── unresolved-questions.md
├── 03-entities/
│   ├── characters/
│   ├── props-and-environment/
│   └── recurring-effects/
├── 04-motion-library/
│   ├── locomotion/
│   ├── attacks/
│   ├── dodges-and-defenses/
│   ├── impacts-and-reactions/
│   ├── aerial-motion/
│   └── secondary-motion/
├── 05-cinematography/
│   ├── shot-types-and-functions.md
│   ├── camera-moves.md
│   ├── cuts-and-transitions.md
│   └── screen-direction-and-axis.md
├── 06-vfx-and-rendering/
│   ├── effect-catalogue.md
│   ├── lighting-and-shadows.md
│   ├── particles-and-trails.md
│   └── compositing-and-depth.md
├── 07-engine-transfer/
│   ├── capability-requirements.md
│   ├── reusable-motion-grammar.md
│   ├── data-model-candidates.md
│   └── validation-scenarios.md
└── 08-quality-control/
    ├── completeness-checklist.md
    ├── cross-scene-consistency.md
    └── open-issues.md
```

## Required scene analysis dimensions

1. **Identity and context:** scene ID, source clip, duration, frame rate if known, narrative/combative function, preceding and following scenes.
2. **Global reading:** complete composition, actors, environment, action intent, dominant visual rhythm, and spatial orientation.
3. **Shot grammar:** every shot, framing, shot size, angle, lens/perspective impression, camera movement, screen direction, cut type, duration, and relation to adjacent shots.
4. **Atomic event ledger:** ordered micro-events with start/end timestamps, subject, action, body parts involved, initial state, transition, end state, contact, reaction, and evidence.
5. **Spatial model:** screen-space positions, relative distances, depth ordering, orientation, trajectories, height, floor/contact plane, landmarks, occlusion, and coordinate confidence.
6. **Kinematics:** pose changes, joint articulation, translation, rotation by axis where observable, path curvature, speed, acceleration, deceleration, pauses, anticipation, impact, recoil, recovery, and follow-through.
7. **Timing and rhythm:** event duration, holds, fast/slow phases, accents, syncopation, overlap, stagger, rhythm changes, perceived beats, and temporal relation between action, camera, and effects.
8. **Easing and motion quality:** observable easing character (linear, ease-in, ease-out, ease-in-out, abrupt, elastic/overshoot, damped, stepped), with estimated curve only when supported by frames.
9. **Combat interaction:** attack/defense intent, range, line of attack, target, contact point, miss/near miss, anticipation cues, force impression, body response, balance, and cause-effect chain.
10. **Secondary motion:** hair, cloth, accessories, debris, dust, environment response, drag, inertia, lag, overlap, and settling.
11. **VFX:** activation/deactivation, origin, direction, shape, scale, color, opacity, layering, trail, particles, distortion, glow, impact flash, persistence, and interaction with scene lighting.
12. **Lighting and rendering:** key/fill/rim light, shadow direction/softness, value contrast, material response, line quality, blur, smear frames, depth cues, compositing, and temporal consistency.
13. **Sound/music when supplied:** onset, duration, accent, synchronization, silence, and relation to cuts and impacts. Do not infer audio from a silent clip.
14. **Continuity and inter-shot relations:** screen direction, pose match, movement continuation, spatial axis, eyelines, velocity continuity, match cuts, deliberate discontinuities, and transition causality.
15. **Engine translation:** reusable capabilities, parameters, constraints, dependencies, deterministic test cases, and limits of what can be inferred from the reference.

## Atomic event record

Each event must answer, where visible:

- **When:** clip timestamp, frame range, duration, and temporal confidence.
- **Who/what:** acting entity and affected entity.
- **Where:** screen position, depth layer, orientation, and relation to landmarks.
- **What changes:** starting pose/state, action, trajectory, ending pose/state.
- **How:** speed profile, acceleration, easing character, rotation, deformation, contact, and overlap.
- **What responds:** opponent, hair, clothing, props, particles, environment, camera, and lighting.
- **How it is shown:** shot size, angle, camera motion, cut, focus, occlusion, and visual emphasis.
- **Why it matters:** narrative/combat function and reusable animation principle.
- **Evidence:** timestamped frames or contact sheet references; observed vs inferred labels.

## Completion standard

A scene is complete only when:
- every shot and cut is accounted for;
- the action has been decomposed into ordered atomic events;
- timing and rhythm are recorded, including pauses and overlaps;
- spatial relations and trajectories are understandable;
- camera framing and shot succession are documented;
- effects, lighting, shadows, and secondary motion are described;
- continuity with adjacent scenes is explicit;
- uncertainties and missing evidence are listed;
- engine requirements and testable scenarios are extracted.

## Workflow

1. Inventory all supplied clips; assign stable IDs without changing source filenames.
2. Establish clip metadata and create a sequence-level timeline.
3. Review each clip as a whole before frame-level analysis.
4. Build a shot boundary and timestamp ledger.
5. Inspect the full composition, then relevant crops/details, without losing the full-frame context.
6. Decompose the action into atomic events and cross-check their ordering.
7. Record spatial, temporal, kinematic, camera, effects, and continuity layers.
8. Compare neighboring clips to reconstruct transitions and persistent state.
9. Extract engine capabilities only after the visual evidence is documented.
10. Run the completeness checklist and mark unresolved items rather than filling gaps with guesses.

The source video remains the evidence archive. This documentation is the durable analytical record; it should make repeated viewing unnecessary for understanding documented facts, while preserving source references for audit and uncertainty resolution.

## Visual evidence assets

Open [the visual-assets index](visual-assets-index.md) for repository-hosted contact sheets and keyframes for the source clips. The sheets are generated from the MP4 files; scene descriptions remain in each SCENE-XXX dossier.
