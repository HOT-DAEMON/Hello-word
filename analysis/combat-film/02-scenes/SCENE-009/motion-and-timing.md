# SCENE-009 — Mouvement et timing

## Base temporelle
36 images vidéo à 30 i/s ; durée nominale 1,2 s. Une image dure environ 33,33 ms. Les fenêtres ci-dessous sont des repères de lecture, pas des mesures de vitesse interpolées.

## Phases
- **0,00–0,33 s — expansion/révélation :** le blanc passe d’un gros plan texturé à une forme plus volumineuse dont les contours deviennent hérissés.
- **0,33–0,67 s — extension :** la masse se projette horizontalement vers la droite ; la forme s’amincit au centre et se fragmente en pointes et petits îlots.
- **0,67–0,90 s — révélation des corps :** les combattants apparaissent au sein de la composition ; les traînées rouges et l’arc cyan accentuent les directions.
- **0,90–1,20 s — accent final :** les silhouettes se séparent visuellement ; le cyan gagne le premier plan, les fragments blancs persistent.

## Qualités de mouvement observables
- Contours irréguliers et pointus plutôt qu’une déformation lisse.
- Extension directionnelle forte de la masse blanche.
- Fragments secondaires qui semblent suivre ou précéder le contour principal.
- Superposition de traits colorés rapides, plus fins et plus nets que la masse blanche.
- La scène privilégie des poses dessinées très contrastées ; la fluidité exacte entre images reste à mesurer sur les 36 frames.

## Mesures non encore établies
- Courbe de vitesse, accélération, easing et durée exacte des holds.
- Nombre de dessins uniques, éventuels doublons et cadence d’animation (1s/2s/3s).
- Vitesse écran en pixels par image et trajectoire des points caractéristiques.
- Synchronisation précise entre animation visuelle et transitoires audio.

## Recommandation de reproduction
Construire chaque effet comme une séquence indépendante avec enveloppes temporelles : apparition, extension, maximum, fragmentation, dissipation. Le mouvement du corps doit rester indépendant du mouvement des trails et des particules.
