# Disposition spatiale — SCENE-008

## Repère écran
- Résolution source : 1280 × 720 ; origine conventionnelle en haut à gauche.
- Axe horizontal : X croît vers la droite ; axe vertical : Y croît vers le bas.
- Le clip ne fournit aucun repère métrique du monde 3D. Les positions ci-dessous sont relatives à l'écran.

## Couches visuelles observées
1. **Fond clair :** champ gris-blanc à vignettage léger, dominant au début et à la fin.
2. **Silhouette sombre supérieure :** masse noire irrégulière qui borde ou pénètre le haut de la forme claire au début.
3. **Masse claire centrale :** grande forme horizontale, à contour déchiqueté et à expansions radiales.
4. **Masse bleu-gris inférieure :** zone sombre floue sous la forme blanche, avec un bord supérieur irrégulier.
5. **Tracés tardifs :** lignes fines noires et bleu-gris, arcs, boucles, segments et petits fragments qui occupent le champ clair.

## Évolution spatiale
- **f0001–f0009 :** la forme claire s'étend latéralement sur une grande partie de la largeur ; son contour supérieur est en contact visuel avec la zone noire et son contour inférieur avec la zone bleu-gris. La forme est donc lue comme une bande/frontière horizontale.
- **f0010–f0016 :** la bande disparaît comme volume plein ; les lignes s'étalent sur un champ plus clair. Les relations de contact avec les anciennes zones supérieure/inférieure ne sont plus lisibles.
- **f0017–f0028 :** les grandes courbes traversent l'image en diagonale et en arcs ; plusieurs segments semblent converger ou se croiser, sans point d'origine stable démontré.
- **f0029–f0039 :** les lignes se fragmentent et se raréfient ; la plupart du champ devient vide. Une masse sombre reste visible au bord supérieur droit à la fin.

## Trajectoires et profondeur
- Les courbes suggèrent des directions de balayage et des mouvements de ruban, mais le plan ne permet pas de reconstruire une trajectoire 3D.
- Aucun objet rigide, horizon stable, sol ou échelle de profondeur n'est visible.
- Le flou bleu-gris du début peut être une ombre, une masse de fond ou un élément de rendu ; son statut spatial exact reste indéterminé.
- Les intersections entre traits sont des croisements graphiques ; elles ne prouvent pas des collisions physiques.

## Implications pour un moteur
Modéliser des couches indépendantes avec coordonnées normalisées écran, masques d'occultation, contours animés et lignes de trajectoire. Ne pas imposer un volume 3D ou une simulation fluide physique si le style cible est une animation 2D dessinée.
