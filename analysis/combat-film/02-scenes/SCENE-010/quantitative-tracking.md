# SCENE-010 — Tracking quantitatif (passe 1)

## Source et méthode
Source locale vérifiée : `testvideo-scene-010.mp4`, 1280×720, 30 i/s, 25 images, 0,833333 s. Chaque index ci-dessous est compté à partir de 1 ; temps de frame = (index−1)/30.

Passe de segmentation effectuée sur les frames décodées :
- OBJ-01 / forme olive : masque HSV large (teinte olive, saturation et luminance minimales), puis boîte englobante de la composante connectée dominante.
- CHAR-01 : estimation de boîte par masque clair dans la région droite, corrigée visuellement lorsque les filigranes/éléments du décor contaminent le masque.
- Les boîtes sont des **rectangles de détection**, pas des contours anatomiques ni des coordonnées 3D.
- Les frames sans détection sont notées « — » ; absence de masque ≠ preuve d'absence de l'élément.

## OBJ-01 — boîte englobante détectée
Coordonnées pixels, origine en haut à gauche ; format x, y, largeur, hauteur.

| Frame | Temps (s) | x | y | w | h | Aire (px²) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0,000 | 204 | 0 | 860 | 656 | 564160 |
| 2 | 0,033 | 0 | 162 | 1190 | 558 | 664020 |
| 3 | 0,067 | 0 | 162 | 1190 | 558 | 664020 |
| 4 | 0,100 | 0 | 161 | 1141 | 559 | 637819 |
| 5 | 0,133 | 0 | 344 | 1046 | 376 | 393296 |
| 6 | 0,167 | 0 | 457 | 898 | 263 | 236174 |
| 7 | 0,200 | 0 | 457 | 899 | 263 | 236437 |
| 8–20 | 0,233–0,633 | — | — | — | — | — |
| 21 | 0,667 | 1120 | 148 | 38 | 53 | 2014 |
| 22–23 | 0,700–0,733 | 1018 | 171 | 49 | 71 | 3479 |
| 24 | 0,767 | 872 | 121 | 231 | 253 | 58443 |
| 25 | 0,800 | 820 | 84 | 236 | 347 | 81892 |

**Interprétation limitée :** OBJ-01 occupe la majeure partie du champ au début et sa boîte se déplace vers le bas entre F2 et F7. Elle n'est plus détectée pendant la phase décor, puis réapparaît à droite en F21–F25. F21 correspond probablement à un petit fragment/zone de couleur, pas nécessairement à l'ensemble de la cape ; l'algorithme ne garantit pas l'identité topologique.

## CHAR-01 — estimation visuelle des boîtes
La silhouette claire est difficile à isoler automatiquement car le personnage comporte des parties noires, des traits fins et des zones blanches du décor/filigrane. Les boîtes suivantes sont donc des estimations visuelles à faible précision, destinées à cadrer une prochaine annotation manuelle.

| Frame | Temps (s) | x min | y min | x max | y max | Confiance |
|---:|---:|---:|---:|---:|---:|---|
| 1 | 0,000 | 860 | 175 | 1075 | 409 | Faible — corps tronqué/masqué |
| 21 | 0,667 | 1069 | 159 | 1148 | 308 | Moyenne |
| 22 | 0,700 | 952 | 187 | 1054 | 379 | Moyenne |
| 23 | 0,733 | 952 | 187 | 1054 | 379 | Moyenne — image très proche de F22 |
| 24 | 0,767 | 857 | 294 | 994 | 514 | Moyenne |
| 25 | 0,800 | 866 | 107 | 1089 | 700 | Faible — forme olive et membres proches/chevauchants |

Ces boîtes ne doivent pas servir directement à calculer une vitesse : elles sont affectées par l'occlusion, le changement de pose et la segmentation partielle.

## Cadence, holds et changements de dessin
- F2 et F3 sont identiques ou quasi identiques à l'échelle de la silhouette olive ; probable hold ou redraw minime.
- F6 et F7 ont des boîtes presque identiques ; la forme peut être tenue pendant une ou plusieurs images.
- F22 et F23 ont une composition du personnage presque identique ; possible hold de deux frames.
- Les autres frames ne sont pas déclarées « uniques » sans comparaison perceptuelle/SSIM complète et inspection des contours.

## Ce que ce tracking permet déjà d'affirmer
1. La grande forme olive descend visiblement entre F2 et F7 ; son rectangle détecté passe de y=162 à y=457.
2. La boîte olive disparaît du masque pendant F8–F20, période où les poteaux dominent le champ.
3. Le sujet clair apparaît dans le quadrant droit en F21 et occupe une région plus grande en F24–F25.
4. La boîte du personnage n'est pas un proxy de profondeur réelle : taille apparente = mouvement, caméra, changement de pose et/ou redessin possibles.

## Limites / prochaine passe
- Annoter manuellement les contours de CHAR-01 et OBJ-01 pour chaque frame, avec masques distincts cape/corps/cheveux/vêtements.
- Suivre les articulations : tête, épaules, coudes, poignets, bassin, genoux, chevilles.
- Tracker les axes/coins de chaque poteau séparément, puis estimer l'homographie du décor pour séparer caméra et mouvement indépendant.
- Comparer les 25 images par SSIM/perceptual hash et mesurer les holds.
- Extraire les courbes de vitesse seulement après annotation cohérente ; aucune vitesse 3D n'est déduite dans cette passe.
- Ajouter une table CSV machine-readable et les captures originales dans `assets/frames/` lorsque leur transfert binaire est effectué.
