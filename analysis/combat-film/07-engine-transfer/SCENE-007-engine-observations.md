# Observations transférables au moteur — SCENE-007

Les éléments suivants sont extraits de la planche-contact et des six images-clés déposées dans `SCENE-007/assets`. Ce sont des capacités candidates à valider, pas un cahier des charges déjà implémenté.

## 1. Visage multioculaire et regard en insert
- Visage pâle entouré de cheveux noirs à bord rouge.
- Plusieurs yeux rouges distribués sur le front et le visage.
- Iris rouge vif, noyau/centre jaune-orangé et contour sombre.
- Peut être montré par macro isolée d'un œil, puis révélation du visage entier.
- **Architecture candidate :** yeux indépendants, paramètres par œil (position, orientation, taille, couleur, visibilité, expression), puis composition du groupe sur le visage.
- **Validation :** cohérence des axes de regard et des occlusions entre yeux, sourcils, mèches et contours du visage ; aucun placement arbitraire qui ignore l'anatomie.

## 2. Expression buccale extrême
- Sourire très large, rangées de dents visibles, contraste blanc/noir marqué.
- Insert facial en gros plan après une séquence de combat.
- **Architecture candidate :** ouverture mandibulaire, forme des lèvres, cavité buccale, dentition et alignement avec le visage doivent rester liés.
- **Validation :** sourire extrême sans rupture du menton, des joues ou de la ligne de mâchoire.

## 3. Cape olive à grande amplitude
- Grande masse textile jaune-olive/vert, très lisible contre le fond sombre.
- Silhouette dentelée, plis internes en aplats vert foncé/noir, zones lumineuses jaune-vert.
- La cape peut traverser le premier plan et masquer le corps.
- **Architecture candidate :** root anchor, panels/masses, groupe de plis, contour, profondeur, occlusion du corps et des armes, inertie/retard par rapport au torse.
- **Validation :** continuité de la racine ; plis et pans ne changent pas de côté sans rotation motivée ; pas de pénétration incohérente dans le bras ou les armes.

## 4. Traînées de lame rouge/rose/blanc
- Arcs très larges, rubans, croissants et lignes de force effilées.
- Cœur blanc/rose, bord rouge incandescent, largeur variable.
- Contrôle de la courbure et de l'épaisseur au long de la trajectoire.
- **Architecture candidate :** le trail doit être dérivé de la trajectoire réelle de l'arme, avec persistance, dissipation et décalage temporel paramétrables.
- **Validation :** aucun trail flottant ; cohérence avec la main, la poignée, la lame et les orientations successives.

## 5. Flashs étoilés et occultation
- Centre blanc-or, rayons multiples de longueur variable.
- Flash peut masquer le contact puis s'étendre en nuage clair.
- **Architecture candidate :** impact event avec centre, forme, rayons, énergie graphique, expansion, enveloppe, durée et occlusion.
- **Validation :** synchronisation au contact apparent ; l'effet doit se déployer depuis le point de croisement et préserver les états pré/post-impact.

## 6. Repositionnement au sol et plans d'environnement
- B en posture très basse, proche d'un montant vertical, puis déplacement au sol.
- Plans presque vides permettant de lire la distance et l'appui.
- **Architecture candidate :** locomotion basse, transferts de poids main/genou/pied, déplacement sur sol incliné, pose de récupération.
- **Validation :** maintien du contact avec le support et continuité du centre de masse ; ne pas confondre glissade, roulade et simple pose accroupie.

## 7. Grammaire de caméra
- Macro des yeux → plan de combat → insert de cape/arme → plan vide avec colonnes → macro du sourire et de l'œil → plan moyen isolé → flash final.
- Les écrans noirs et les changements d'échelle font partie du rythme ; ne pas interpoler tout le clip comme un mouvement continu.
- **Validation :** exporter des plans unitaires, vérifier leurs raccords et conserver une timeline de shot indépendante de la timeline d'animation.

## Scénarios de validation candidats
### TEST-SCENE-007-MULTI-EYE-01
Produire un visage avec plusieurs yeux rouges et centres jaune-orangé, en macro puis en vue complète ; tester alignement, profondeur, occlusion et cohérence du regard.

### TEST-SCENE-007-OLIVE-CAPE-02
Animer une grande cape olive qui traverse le premier plan ; vérifier racine, plis, inertie, profondeur et collision avec le torse/arme.

### TEST-SCENE-007-RED-TRAIL-03
Faire suivre à une traînée rouge-blanc un arc de lame réel, avec épaisseur variable et dissipation ; vérifier l'ancrage.

### TEST-SCENE-007-FLASH-04
Déclencher un starburst au point de croisement, puis expansion claire et occultation ; vérifier la cohérence temporelle et le retour au plan.

### TEST-SCENE-007-GROUND-RECOVERY-05
Faire passer le combattant d'une posture basse à un déplacement près du sol ; vérifier les contacts, la stabilité et la continuité du vêtement/cape.
