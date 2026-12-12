# Observations transférables au moteur — SCENE-005

Ce document extrait des capacités visibles et testables. Il ne transforme pas les hypothèses d'identification ou de causalité en exigences obligatoires.

## 1. Animation d'une attaque à arme chaînée
- Manche tenu par une main avec grip stable.
- Tête métallique lourde, volumétrique et bleutée.
- Chaîne de gros maillons alternés, chaque lien ayant une orientation locale.
- Trajectoire continue de la chaîne qui peut devenir un grand arc.
- Paramètres candidats : longueur, masse apparente, pivots, tension, retard des maillons, courbure du chemin, inertie, amplitude, vitesse et phase de retour.
- Test : suivre la relation main → manche → tête → chaque maillon sans cassure de connexion.

## 2. Trails d'armes
### Trail rouge
- Arc épais en croissant, cœur clair, bord rouge/orange et extrémités fines.
- Paramètres : courbure, largeur, gradient, intensité, opacité, durée de persistance, vitesse de disparition.
### Trail cyan/blanc
- Ruban large, incurvé, bord cyan, cœur blanc, motifs ovales répétés.
- Paramètres : chemin, largeur, répétition, phase, épaisseur locale, effilochage terminal, opacité.
- Test : la forme doit suivre la trajectoire effective de l'arme et ne pas flotter indépendamment.

## 3. Impacts graphiques
- Starburst blanc-or à rayons multiples, longueur irrégulière et petites étincelles.
- Nuage de poussière blanc-beige à ombrage rose-gris et fragments bleus.
- Paramètres : centre, expansion, silhouette déchiquetée, volume, durée, dispersion des fragments, dissipation.
- Test : synchronisation image près du point de croisement et conservation des silhouettes avant/après impact.

## 4. Chorégraphie de duel
- Approche de B depuis une zone distante.
- Réponse de A par inclinaison/rotation et présentation de la lame.
- Enchaînement de croisements, contre-mouvements et réorientations rapides.
- Séparation avec déplacement final et pose basse.
- Paramètres : trajectoires de centre de masse, portée, orientation du torse, bras/poignets, contact/near miss, recul, recovery.
- Test : reconstruction lisible même lorsque la caméra change d'axe.

## 5. Chevelure et cape
- A : queue de cheval très longue, noire avec accent rouge, grandes masses et pointes ; retard apparent par rapport au torse.
- B : grande forme textile olive qui suit le corps avec inertie et amplifie la silhouette.
- Paramètres : ancrage racine, courbure, retard, amplitude, compression/extension, occultation, retour au repos.
- Test : la chevelure et la cape ne doivent pas pénétrer les armes ni changer de côté sans transition motivée.

## 6. Langage de caméra
- Passage d'un plan de confrontation à un nuage opaque, puis inserts très macro.
- Inserts sur bouche, prise en main, tête d'arme et maillons de chaîne.
- Trajectoires abstraites sur fond noir, retour à des plans de combat rapides, puis plongée inclinée finale.
- Paramètres : shot scale, angle, durée, axe, cut, movement, foreground occlusion, focus/negative space.
- Test : restituer le rythme de la séquence sans perdre les relations A/B.

## Scénarios de validation candidats
### TEST-SCENE-005-CHAINED-WEAPON-01
- Reproduire une main qui conserve le grip sur le manche, une tête métallique et une chaîne avec maillons orientés.
- Vérifier l'absence de rupture entre l'arme et la main, et la continuité de courbure entre les maillons.
- Produire un balayage cyan/blanc qui suit réellement la trajectoire de la chaîne.

### TEST-SCENE-005-RED-BLADE-TRAIL-02
- Lame tenue dans une main ; arc rouge incurvé, largeur variable, cœur clair et disparition progressive.
- Vérifier l'ancrage du trail, son timing et son absence de scintillement arbitraire.

### TEST-SCENE-005-IMPACT-AND-KNOCKBACK-03
- Deux combattants avec attaque, croisement, flash, réaction puis déplacement vers le sol.
- Mesurer la continuité des poses, le recul, les trajectoires et le maintien final.
- Ne pas valider une force physique réaliste à partir de ce seul style graphique.
