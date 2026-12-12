# Effets et rendu — SCENE-008

## Palette et matière visuelle
- Blanc/gris clair : masse principale et fond.
- Noir : silhouettes supérieures, contours et lignes dominantes.
- Bleu-gris sombre : masse inférieure floue au début.
- Bleu-gris pâle : quelques traits secondaires tardifs.
- Pas de couleur saturée ni de source lumineuse ponctuelle clairement identifiable.

## Effets observables
1. **Silhouette organique :** bord supérieur en crêtes arrondies et creux ; bord inférieur plus aigu, dentelé et parfois radial.
2. **Expansion graphique :** la forme claire gagne du terrain et projette des pointes.
3. **Ombre / masse inférieure :** zone bleu-gris floue, qui renforce la séparation clair/sombre ; nature exacte inconnue.
4. **Lignes d'énergie / trajectoires :** traits fins, courbes, arcs, rubans, segments et boucles dans la seconde partie.
5. **Fragments :** petites marques isolées qui semblent se détacher des courbes principales.
6. **Dissipation :** réduction de la densité des traits avant le terme du clip.
7. **Vignettage / fond :** léger assombrissement périphérique sur le champ clair.

## Qualité de trait
- Contours irréguliers, avec variations de longueur et d'angle des pointes.
- Certaines lignes sont doubles ou repassées, donnant une impression de correction / dessin animé à la main.
- Les grandes courbes sont plus fluides que les petites dentelures du contour.
- Les traits ne possèdent pas tous la même épaisseur ni la même intensité.

## Lumière et ombrage
Aucun éclairage 3D directionnel ne peut être inféré. Le contraste est essentiellement graphique : aplats, silhouette, dégradé flou bleu-gris et fond vignetté. Ne pas assimiler automatiquement le gris inférieur à une ombre portée physiquement cohérente.

## Architecture de rendu à prévoir
- Calque de masse (aplat + contour).
- Générateur de contour animé avec contrôle local des crêtes, pointes, creux, fréquence et amplitude.
- Calque de lignes secondaires (courbes Bézier / splines) avec épaisseur, opacité, couleur, durée et ordre d'apparition.
- Calque de fragments indépendants, avec impulsion, orientation, longueur et extinction.
- Calque de fond/vignettage et couche floue optionnelle.
- Compositing qui gère occultation et superposition entre masses et traits.

## Limites des preuves
Le clip ne montre pas la matière en haute définition ni une interaction avec un objet reconnaissable. La simulation de fluide peut être une option d'outil, mais n'est pas une exigence déduite de cette seule référence.
