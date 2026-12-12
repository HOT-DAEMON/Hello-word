# Mouvement et temporalité — SCENE-007

## Base
- 30 i/s ; 299 images ; durée 9,967 s.
- Intervalle nominal entre images : 33,33 ms.
- La planche-contact présente 48 échantillons espacés régulièrement ; les temps de plan et d'événement sont donc des intervalles approximatifs, pas des mesures sub-frame.

## Carte des temps
| Phase | Intervalle | Durée | Dynamique |
|---|---:|---:|---|
| Regard / révélation | 0,20–1,70 s | 1,50 s | Inserts macro, changement d'échelle, holds et accent de lame |
| Transition | 1,70–2,23 s | 0,53 s | Noir, puis trait isolé |
| Reprise du duel | 2,23–3,33 s | 1,10 s | Approches et échanges rapides, trails rouges/blancs |
| Transition | 3,33–3,67 s | 0,34 s | Noir |
| Croisement / impact | 3,67–4,53 s | 0,86 s | Arme levée, trails, flashes étoilés |
| Déplacement et cape | 4,53–6,67 s | 2,14 s | Mouvement de B, grande cape olive, A en posture compacte, balayage rouge |
| B au sol | 6,67–8,13 s | 1,46 s | Plans d'environnement et déplacement très bas près du sol |
| Regard / pose | 8,13–9,20 s | 1,07 s | Sourire, œil, puis pose debout de A |
| Effet final | 9,20–9,97 s | 0,77 s | Activation rouge/blanc et occultation claire |

## Mouvement corporel
### A
- Macro sur les yeux avant de réexposer la tête et le vêtement violet.
- Pendant le duel, la masse capillaire noire/rouge suit les changements de pose et occupe une grande aire écran.
- A alterne pose fermée/compacte, pivots et présentations de la lame.
- Vers 8,9 s, A est debout, isolé dans un plan plus large, lame dirigée vers le sol.
- Le sourire et l'œil rouge sont des inserts expressifs ; ils n'établissent pas à eux seuls une action physique.

### B
- Cape olive de grande amplitude, souvent retardée par rapport au torse et projetée dans le premier plan.
- Après les échanges, B apparaît bas, près du sol et d'une colonne ; il étend puis replie sa posture.
- La phase 7,0–8,1 s pourrait représenter une esquive ou une récupération au sol, mais la cause n'est pas montrée.
- L'arme n'est pas continuellement visible dans les plans bas.

## Secondaire motion
- La cape olive de B est un élément dominant : elle peut cacher le corps, créer un grand arc de mouvement et revenir autour du dos/épaule.
- Les cheveux de A présentent des pointes et une large courbe arrière ; les petits mouvements ne sont pas résolus à l'échelle des échantillons.
- Les trails rouges et les nuages blancs se déplacent plus vite visuellement que les corps et produisent des masquages temporaires.

## Holds, accélérations et easing
- Plusieurs inserts et écrans noirs sont maintenus plusieurs images.
- Les transitions de pose et de cadrage sont très abruptes, caractéristiques d'une animation stylisée à poses-clés.
- Les flashes étoilés sont des accents quasi instantanés suivis d'une expansion lumineuse.
- Aucune courbe d'accélération ou d'easing numérique ne peut être reconstruite précisément avec la planche-contact seule. Le moteur devra permettre des holds, des changements en stepped timing, des accélérations apparentes et des overshoots dessinés sans imposer une interpolation lisse.

## Rotation et contact
Aucune valeur X/Y/Z en degrés n'est donnée : les changements d'orientation sont visibles en espace écran, mais la caméra pivote/coupe et le corps est souvent occulté.
