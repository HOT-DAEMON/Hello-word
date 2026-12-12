# SCENE-010 — Mouvement et timing

## Cadence
25 images à 30 i/s, soit 33,333 ms par frame. La durée affichée est 0,833333 s.

## Phases dynamiques
- **0–0,100 s (F1–F4)** : gros plan sur la forme olive ; contours et plis changent légèrement. Les F2–F3 sont très proches visuellement, ce qui peut signaler un hold ou une variation limitée.
- **0,133–0,233 s (F5–F8)** : retrait rapide de la masse olive vers le bas, avec reveal progressif du décor.
- **0,267–0,633 s (F9–F20)** : longue phase dominée par les poteaux ; changements relativement subtils de position, largeur et inclinaison. Possible mouvement caméra lent ou hold avec variations de décor.
- **0,667–0,800 s (F21–F25)** : apparition puis agrandissement rapide du personnage ; pose finale en extension.

## Fluidité et rythme
Le contraste temporel majeur oppose une phase médiane relativement vide à une apparition finale rapide. La scène utilise la durée d'attente pour isoler la silhouette lorsqu'elle apparaît. La croissance de taille du personnage est nette sur cinq images, mais le clip est trop court pour établir une accélération continue fiable.

## Mesures encore nécessaires
- Détection pixel-à-pixel des doublons et holds.
- Tracking du centre et du contour de CHAR-01.
- Tracking des extrémités de OBJ-01 et du disque.
- Courbe vitesse/accélération, easing et nombre de dessins uniques.
- Détermination du mouvement caméra par compensation des poteaux.

## Note de reproduction
Ne pas lisser automatiquement la phase F21–F25 : préserver l'accent d'apparition. Utiliser une enveloppe distincte pour le personnage, la forme olive et le décor.
