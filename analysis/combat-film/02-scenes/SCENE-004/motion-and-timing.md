# Mouvement et temporalité — SCENE-004

## Base temporelle
- Vidéo : 30 images/s, 23 images.
- Image 0 : 0,000 s ; image 22 : 0,733 s.
- Durée de conteneur : 0,766667 s.
- Un intervalle d'image = 0,033333 s.

## Carte des temps
| Phase | Intervalle | Durée | Rythme visuel | Description |
|---|---:|---:|---|---|
| A | 0,000–0,100 s | 0,100 s | Changements par à-coups/holds | Bande dorée et disques blancs ; approche du disque central |
| B | 0,100–0,267 s | 0,167 s | Accélération apparente | Le disque grandit, se coupe par le haut ; le volume triangulaire s'étend vers le bas |
| C | 0,267–0,400 s | 0,133 s | Accent graphique | Grande forme grisâtre, contour dentelé et hachures ; début de révélation de la silhouette |
| D | 0,400–0,533 s | 0,133 s | Révélation | Cheveux, torse violet et arme émergent ; personnage encore compact |
| E | 0,533–0,667 s | 0,134 s | Pose qui s'ouvre | Le personnage se redresse/présente son arme ; cheveux décrivent une grande courbe |
| F | 0,667–0,767 s | 0,100 s | Maintien final | Pose rapprochée, regard et arme lisibles ; aucune attaque n'est exécutée |

## Holds et cadence d'animation
Une comparaison numérique des images successives (différence moyenne de pixels sur échelle 0–255) révèle plusieurs quasi-holds :
- images 1–2 : différence moyenne ≈ 0,05 ;
- images 3–4 : ≈ 0,01 ;
- images 5–6 : ≈ 0,00 ;
- images 8–9 : ≈ 0,03.
Ces paires sont pratiquement identiques et correspondent à des images tenues ou à une animation très réduite. Les images 15–16, 18–19 et 21–22 montrent également des poses proches, avec de faibles variations locales.
**MEASURED :** calcul de différence pixel à pixel entre images consécutives après décodage du MP4. Ceci décrit les images encodées, pas le rythme d'exposition original de l'animateur.

## Profil de mouvement
- **Caméra/cadrage :** changement d'échelle important et apparent rapprochement vers le personnage ; translation exacte inconnue.
- **Personnage :** silhouette qui devient plus lisible puis plus grande ; pose d'abord compacte, puis plus redressée et présentée vers la caméra.
- **Tête :** visage se découvre progressivement ; rotation fine impossible à mesurer.
- **Tronc :** s'ouvre et devient plus vertical par rapport au cadre.
- **Bras/main :** prise sur la poignée de l'arme devient lisible ; la main reste proche du bas gauche du corps.
- **Jambes :** posture fléchie suggérée, mais hors champ/occlusion partielle.
- **Chevelure :** la grande queue de cheval passe d'une boucle plus verticale à un arc orienté haut-gauche. Elle agit comme une masse secondaire qui amplifie la pose.
- **Arme :** l'axe clair se présente de plus en plus largement dans le premier plan ; pas de swing complet.
- **Rotation X/Y/Z :** axes monde inconnus ; ne pas fournir de degrés.
- **Vitesse/accélération :** seules les modifications écran rapides sont visibles ; aucune vitesse physique ne peut être calculée sans échelle et caméra connue.
- **Easing :** succession de holds, changements brusques de dessin et accroissement de l'échelle apparente. Aucune courbe paramétrique d'easing ne peut être affirmée.
- **Anticipation, contact, recul, récupération :** non observés.

## Rythme et accent
Le moment d'accent se situe autour de 0,333–0,467 s : la forme pâle/triangulaire se résout en silhouette de personnage. Le dernier tiers utilise un changement de pose plus lisible puis un maintien final. La tension provient du reveal et de la pose armée, non d'une séquence complète d'attaque-impact-réaction.

## Audio
Une piste AAC stéréo de 0,767 s est présente. Elle n'a pas été écoutée ni synchronisée avec les images. Aucune attribution de bruit d'arme, d'impact, de souffle, de voix ou de musique n'est faite.
