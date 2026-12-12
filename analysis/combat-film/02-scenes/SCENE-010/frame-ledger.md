# SCENE-010 — Registre des images

- 25 images vidéo, 30 i/s, 1280×720.
- Durée nominale : 25 / 30 = 0,833333 s.
- Intervalle temporel entre images : 33,333 ms.
- La vidéo ne permet pas à elle seule de savoir si chaque frame correspond à un dessin unique ou à une cadence 1/2/3.

| Frame | Temps (s) | Élément dominant | État de composition |
|---:|---:|---|---|
| 1 | 0,000 | Forme olive + personnage tronqué + cyan | Gros plan oblique / occlusion |
| 2 | 0,033 | Forme olive | Macro |
| 3 | 0,067 | Forme olive | Hold/variation |
| 4 | 0,100 | Forme olive + boucle olive | Déformation/retrait |
| 5 | 0,133 | Olive + poteau | Décor révélé |
| 6 | 0,167 | Olive basse + poteaux | Retrait |
| 7 | 0,200 | Olive basse + poteaux | Retrait |
| 8 | 0,233 | Poteaux | Champ dégagé |
| 9 | 0,267 | Poteaux | Décor |
| 10 | 0,300 | Poteaux | Variation apparente |
| 11 | 0,333 | Poteaux / noir | Hold possible |
| 12 | 0,367 | Poteau large | Variation d'échelle |
| 13 | 0,400 | Poteaux | Continuité |
| 14 | 0,433 | Poteau large | Accent spatial |
| 15 | 0,467 | Poteaux | Variation |
| 16 | 0,500 | Poteaux | Hold possible |
| 17 | 0,533 | Poteaux | Variation |
| 18 | 0,567 | Poteaux | Variation |
| 19 | 0,600 | Poteaux | Hold/variation |
| 20 | 0,633 | Poteaux | Dernière phase vide |
| 21 | 0,667 | Petite silhouette claire | Entrée |
| 22 | 0,700 | Personnage + olive | Reveal |
| 23 | 0,733 | Personnage + olive | Pose en progression |
| 24 | 0,767 | Personnage + ligne + disque | Pose aérienne |
| 25 | 0,800 | Personnage + forme olive | Accent final / coupe du clip |

Extraction reproductible :
```bash
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames -of json testvideo-scene-010.mp4
ffmpeg -i testvideo-scene-010.mp4 -vsync 0 assets/frame-%03d.png
```

Les assets binaires extraits ne sont pas encore déclarés déposés sur GitHub ; vérifier leur présence dans `assets/` avant de considérer cette étape achevée.
