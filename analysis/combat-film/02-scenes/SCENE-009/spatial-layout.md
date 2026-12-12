# SCENE-009 — Spatialité et occupation du cadre

## Repère écran
Coordonnées normalisées : origine en haut à gauche ; x augmente vers la droite, y vers le bas. Cette description est qualitative, sans reconstruction métrique.

## Éléments
- **Fond :** noir quasi uniforme, sans profondeur atmosphérique clairement lisible.
- **Sol :** plan gris bleuté occupant le bas du cadre dans les plans larges ; lignes/ombres obliques suggèrent une surface plane.
- **Poteaux :** éléments verticaux gris bleuté, répartis à différentes positions horizontales ; ils servent de repères de profondeur.
- **Masse blanche :** entre depuis la gauche / occupe le premier plan, s’étire vers la droite puis s’ouvre en volutes et fragments.
- **Combattant A (désignation provisoire) :** silhouette à dominante sombre/violette, visible vers le centre-droit lors de la révélation.
- **Combattant B (désignation provisoire) :** silhouette plus claire/grise avec grande forme vert olive derrière/au-dessus ; position centrale puis légèrement droite selon le cadrage.
- **Effets colorés :** traits rouges/roses diagonaux traversant la zone centrale ; effet cyan au-dessus puis au premier plan droit.

## Relations de profondeur observables
1. La masse blanche masque partiellement les combattants : elle est compositée devant eux au moins dans plusieurs images.
2. Le grand effet cyan final est au premier plan et masque une partie du personnage situé à droite.
3. Les poteaux restent derrière les silhouettes et les effets principaux.
4. Le sol est sous les combattants ; les ombres/traits au sol ancrent partiellement la scène.

## Axes d’action
- Direction dominante de la traînée blanche : gauche vers droite (lecture écran).
- Traînées rouges/roses : diagonales obliques, globalement du bas-gauche vers le haut-droit sur les images où elles sont lisibles.
- Effet cyan : courbe/arc supérieur puis balayage vertical-diagonal vers le bas du cadre.
- La profondeur caméra réelle, les distances métriques et les trajectoires 3D ne sont pas déductibles d’un seul plan 2D.

## À reconstruire dans un moteur
Utiliser des couches distinctes (décor arrière, personnages, masse blanche, trails rouges, arc cyan, fragments, ombres/sol) avec des masques d’occlusion animables. Éviter de fusionner les traînées et les personnages en une seule silhouette.
