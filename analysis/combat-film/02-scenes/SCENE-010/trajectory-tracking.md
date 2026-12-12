# SCENE-010 — Suivi des trajectoires

## Trajectoires candidates (qualitatives)
| ID suivi | Fenêtre | Mouvement apparent | Ce qu'on peut affirmer |
|---|---|---|---|
| TR-01 — OBJ-01 | F1–F7 | Masse olive dominante, puis déplacement vers le bas et sortie du champ. | Translation apparente vers le bas et changement de contour. |
| TR-02 — ENV-02/03 | F5–F20 | Poteaux révélés ; leurs positions/largeurs apparentes évoluent. | Variation écran visible ; cause caméra/dessin non résolue. |
| TR-03 — CHAR-01 | F21–F25 | Silhouette à droite, petite puis plus grande, pose diagonale. | Croissance de taille et changement de pose. |
| TR-04 — OBJ-03 | F24–F25 | Disque gris reste près du coin supérieur droit. | Position relativement stable sur deux frames seulement. |
| TR-05 — FX-02 | F24–F25 | Ligne discontinue entre le personnage/forme olive et le disque. | Relation visuelle ; trajectoire temporelle inconnue. |

## Données à extraire dans la prochaine passe
Pour chaque frame : centre de boîte englobante (cx, cy), largeur, hauteur, angle du principal axe, contour, points d'extrémité, visibilité (%), couche d'occlusion.
- CHAR-01 : tête, sternum, bassin, mains, pieds.
- OBJ-01 : racine supposée, bord libre, pointe, courbes de pli.
- ENV-02/03 : quatre coins/axe central de chaque poteau.
- OBJ-03 : centre et rayon du disque.
- FX-02 : points de contrôle de la ligne discontinue.

## Précaution
Ne pas attribuer une trajectoire 3D ou une vitesse physique à partir de la seule trajectoire écran. La ligne pointillée n'est pas automatiquement une corde ou une chaîne.
