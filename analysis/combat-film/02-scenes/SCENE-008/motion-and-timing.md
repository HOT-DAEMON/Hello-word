# Mouvement et timing — SCENE-008

## Cadence mesurée
- 30 images/s ; 40 images ; durée nominale 1,333 s.
- Chaque image représente environ 33,3 ms.
- Les intervalles sont très courts : l'effet doit être lu comme une animation rapide, avec des changements de silhouette perceptibles d'une image à l'autre.

## Phases temporelles
| Phase | Temps | Dynamique observable | Lecture du rythme |
|---|---:|---|---|
| Apparition | 0,033–0,133 s | La forme claire surgit et s'établit très rapidement. | Entrée brusque, sans montée lente visible. |
| Expansion / crénelage | 0,133–0,333 s | Les crêtes, pointes et creux se multiplient ; le bord inférieur devient radial et dentelé. | Accélération visuelle par augmentation de complexité. |
| Dissolution de masse | 0,333–0,433 s | La silhouette pleine cède la place à un champ de lignes. | Transition abrupte. |
| Dispersion des tracés | 0,433–0,833 s | Les lignes s'étirent, s'enroulent et traversent l'image. | Mouvement fluide mais discontinu dans le dessin ; trajectoires successives. |
| Résidus / extinction | 0,833–1,333 s | Les courbes s'espacent et les marques diminuent. | Décélération visuelle et dissipation. |

## Types de mouvement
- **Contour animé :** crêtes et pointes changent de forme ; la silhouette n'est pas simplement translatée.
- **Expansion :** la masse claire gagne en largeur et en irrégularité.
- **Propagation apparente :** des pointes radiales et des traits qui s'étirent donnent une impression d'énergie qui se propage.
- **Courbure :** les lignes tardives forment arcs, S, boucles et rubans.
- **Dissipation :** diminution progressive de la densité et de la longueur des marques.
- **Mouvement caméra :** non confirmé. Les changements d'échelle apparente peuvent être dus au dessin lui-même.

## Easing
Aucune courbe d'easing ne peut être mesurée précisément sur 40 images sans suivre un point matériel stable. Qualitativement :
- entrée rapide ;
- expansion/complexification forte sur quelques images ;
- transition de représentation abrupte ;
- tracés avec prolongements et courbures ;
- extinction graduelle par raréfaction.

## Recommandation de reproduction
Un moteur doit permettre à la fois :
1. un contour organique non rigide animé image par image ou par déformation contrôlée ;
2. des lignes secondaires avec trajectoires indépendantes ;
3. des délais distincts entre masse principale, projections et résidus ;
4. une extinction par réduction de densité, longueur et contraste, et pas seulement par fondu global.
