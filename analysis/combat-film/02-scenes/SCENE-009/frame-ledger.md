# SCENE-009 — Registre des images

Vidéo : 36 frames à 30 i/s. Le tableau sélectionne des repères de lecture ; il ne remplace pas l’inspection des 36 images.

| Frame | Temps | Contenu à relever |
|---:|---:|---|
| 0 | 0,000 s | Gros plan blanc texturé, arrière-plan presque entièrement sombre |
| 5 | 0,167 s | Contour blanc plus hérissé, premiers indices du fond |
| 10 | 0,333 s | Révélation du décor sombre et du volume blanc |
| 15 | 0,500 s | Masse blanche étirée horizontalement, poteau vertical et sol visibles |
| 20 | 0,667 s | Extension blanche et premiers détails de silhouettes/effets |
| 25 | 0,833 s | Combattants plus lisibles, lignes rouges et accent cyan |
| 30 | 1,000 s | Composition de combat plus dense, fragments blancs persistants |
| 35 | 1,167 s | Grand effet cyan au premier plan, personnages partiellement masqués |

## Extraction reproductible
Commande utilisée pour la vidéo :
```bash
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate,avg_frame_rate,nb_frames,codec_name -of json testvideo-scene-009.mp4
```

Extraction des huit repères :
```bash
ffmpeg -i testvideo-scene-009.mp4 -vf "select='eq(n,0)+eq(n,5)+eq(n,10)+eq(n,15)+eq(n,20)+eq(n,25)+eq(n,30)+eq(n,35)'" -vsync 0 assets/key-%02d.png
```

La planche-contact et les images individuelles ne sont pas encore présentes dans ce dépôt ; ne pas interpréter ce registre comme une preuve de dépôt des captures.
