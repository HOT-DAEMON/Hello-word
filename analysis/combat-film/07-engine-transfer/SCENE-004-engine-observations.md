# Observations transférables au moteur — SCENE-004

Ce fichier extrait des principes de composition et de mouvement directement visibles. Il ne prétend pas identifier le personnage ni l'objet initial.

## 1. Reveal par masque en profondeur
- Grand aplat circulaire clair qui grossit et sort du cadre.
- Forme centrale gris-bleu, triangulaire/entonnoir, bordée de noir.
- Contour irrégulier, dents et hachures.
- Sujet révélé à travers ou derrière cette forme.
- Paramètres candidats : scale, aspect ratio, edge roughness, opacity/contrast progression, mask reveal, hold duration.
- Ne pas coder comme « explosion » ou « fumée » avant identification de la forme.

## 2. Lignes de vitesse dessinées
- Traits fins diagonaux sur le fond, de longueurs et d'angles variés.
- Hachures noires regroupées autour de la zone d'accent.
- Distribution non uniforme : zones denses près du reveal et de la silhouette, espaces laissés calmes ailleurs.
- Paramètres candidats : orientation, longueur, densité, distribution, durée, entrée/sortie et relation à la caméra.

## 3. Silhouette capillaire stylisée
- Masse principale très sombre.
- Bord rouge/orangé vif qui détache les mèches du fond.
- Queue de cheval haute et longue, décrivant une grande courbe en C/S.
- Pointes séparées à l'extrémité ; contours irréguliers.
- La masse capillaire change de courbure/extension pendant l'ouverture de la pose.
- Paramètres candidats : root anchor, arc amplitude, curl, tip direction, silhouette spikes, outline accent, secondary lag.

## 4. Pose de garde révélée rapidement
- Départ en silhouette compacte et inclinée.
- Ouverture du torse et visage plus frontal/plongeant.
- Une main reste reliée à une poignée d'arme.
- Arme longue claire présentée en diagonale au premier plan.
- Transition sur très peu d'images avec poses tenues.
- Paramètres candidats : pose keyframes, hold frames, torso opening, head orientation, grip anchor, weapon axis.

## 5. Cadence sur holds
- Quasi-holds mesurés sur plusieurs paires de frames successives.
- Éviter d'interpoler systématiquement tous les changements.
- Autoriser des poses maintenues, puis des changements brusques, puis un nouveau maintien.
- Tests : comparaison de rendu image à image, durée des holds, continuité de contour, stabilité des accessoires.

## Scénario de validation candidat
**TEST-SCENE-004-REVEAL-01**
- Durée : 0,767 s ; 30 i/s ; 1280 × 720 ; 23 images.
- Départ : fond bleu-gris quadrillé, bande ocre verticale et disques pâles.
- Reveal : disque clair agrandi + volume gris pointu à bord irrégulier ; sujet initialement masqué.
- Sujet : combattant stylisé avec grande queue de cheval noire/rouge, vêtement supérieur violet, arme claire tenue en diagonale.
- Motion : silhouette qui se clarifie, pose compacte qui s'ouvre, échelle écran qui augmente ; holds explicitement configurables.
- Assertions : aucune cassure de silhouette ; racine capillaire stable ; queue de cheval cohérente d'une pose à l'autre ; main et poignée conservent leur relation ; arme reste dans le même système de coordonnées ; les hachures ne scintillent pas aléatoirement.
- Limite : ne pas valider l'identité de la forme initiale ni la fidélité d'une action de combat sans plans voisins.
