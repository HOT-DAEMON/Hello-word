# SCENE-010 — Profondeur et perspective

## Indices observables
- Plusieurs bandes verticales gris-bleu ont des largeurs et positions différentes.
- Certaines bandes semblent converger ou changer d'inclinaison d'une image à l'autre.
- La silhouette apparaît petite à la frame 21 et beaucoup plus grande à la frame 25.
- La forme olive est très grande en gros plan initial, puis réapparaît derrière le personnage final.

## Interprétations possibles
1. **Mouvement de caméra** : translation/zoom le long d'un environnement vertical.
2. **Déplacement du personnage** : approche vers la caméra, avec croissance de taille apparente.
3. **Animation graphique 2D** : poteaux et personnage redessinés/agrandis sans géométrie de perspective continue.
4. **Combinaison** : décor en parallaxe et personnage animé sur une couche indépendante.

Aucune de ces hypothèses ne peut être confirmée par la seule échelle apparente.

## Ce qui manque pour reconstruire la 3D
- Points de fuite stables et lignes de construction du décor.
- Parallaxe mesurée entre poteaux proches et lointains.
- Échelle de référence connue sur le personnage.
- Coordonnées et contours suivis frame par frame.
- Rotation caméra, focale simulée et profondeur des plans.

## Décision moteur
Modéliser provisoirement les poteaux comme couches 2.5D indépendantes avec profondeur paramétrique. Garder le personnage et la forme olive sur des rigs séparés ; exposer une option « caméra », une option « scale personnage » et une option « déplacement Z » pour tester les trois explications.
