# Observations transférables au moteur — SCENE-003

Ce document extrait uniquement des motifs visuels présents dans SCENE-003. Il ne constitue pas encore une spécification d'implémentation, et ne suppose pas que l'objet exact a été identifié.

## Capacités visuelles candidates

### 1. Assemblage de panneaux facettés
- Aplats sombres séparés par des coutures angulaires.
- Contours noirs de largeur et de régularité variables.
- Superposition de panneaux produisant une profondeur graphique sans géométrie réaliste explicite.
- Contrôle du ratio entre grande surface calme et détails d'arête.

### 2. Hachures d'arêtes
- Bande de hachures alignée sur une limite de forme.
- Densité variable le long de la courbe.
- Hachures courtes, irrégulières et orientées vers l'intérieur/extérieur du volume.
- Variation de couleur entre crème, beige et noir.
- Tests à prévoir : contour droit, courbe, angle aigu, surface interrompue, densité faible/forte.

### 3. Accents lumineux localisés
- Noyau jaune-or elliptique ou circulaire.
- Halo doux plus large que le noyau.
- Variation d'échelle et de luminosité.
- Ancrage apparent sur des raccords ou des plaques.
- Distinguer paramétriquement un reflet de surface d'un élément émissif/composité.

### 4. Pièces mécaniques rapportées
- Plaques bleu-noir ou gris foncé.
- Barres/traverses dorées sur plusieurs axes.
- Fixations rondes claires à contour sombre.
- Raccord carré/losangé avec noyau central.
- Bande diagonale à motifs répétés (maillons/ajours non identifiés).

### 5. Mise en scène macro
- Caméra ou objet parcourant un assemblage en conservant des détails lisibles.
- Variation continue de l'échelle apparente.
- Maintien de la cohérence des contours et des matériaux pendant le déplacement.
- Sortie de plan en détail serré, sans révélation complète de l'objet.

## Scénario de validation candidat
**TEST-SCENE-003-MACRO-01**
- Sortie : séquence 16:9, 1280 × 720, 30 i/s, 2,4 s.
- Composition : assemblage abstrait sombre, plaques facettées, raccord central, traverses dorées, fixations rondes et rail segmenté.
- Motion : parcours macro oblique continu ; mouvement caméra/objet paramétrable indépendamment.
- Rendering : contours noirs, hachures d'arêtes, noyaux lumineux jaune-or et halos doux.
- Assertions visuelles : aucune rupture aléatoire de contour ; rivets maintenus en place relativement aux plaques ; rail segmenté cohérent ; accents lumineux correctement ancrés ; transitions temporelles sans scintillement involontaire.
- Limite : ne pas valider une reproduction fidèle de l'objet tant que sa silhouette globale et son identité ne sont pas établies.
