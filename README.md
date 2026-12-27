# Générateur de maillots multi-sports

Atelier 3D pour créer des maillots et des tenues complètes de **football**, **rugby** et **basket** : logos de clubs et de sélections, équipementiers, sponsors, motifs, cols, flocage, présentations (joueur, joueuse, mannequin, cintre, à plat), export PNG et vidéo de conférence de presse.

Projet personnel, sans but commercial.

## Lancer l'application

L'application est faite de fichiers statiques, sans étape de construction. Il faut juste un petit serveur local :

```bash
python3 -m http.server 8000 --directory app
```

Puis ouvrir <http://localhost:8000>. Le navigateur doit accepter la 3D (WebGL). L'export vidéo demande un navigateur récent.

## Organisation

| Dossier | Contenu |
| --- | --- |
| `app/` | L'application : `js/` (code), `css/`, `lib/` (three.js, mp4-muxer), `data/` (logos), `geo/` (formes 3D, peaux, cheveux, chaussures) |
| `tools/` | Scripts qui ont fabriqué `app/data` et `app/geo` |
| `data/` | Listes de départ : championnats, équipementiers, sponsors |
| `node/` | Dépendances des scripts (`npm ci` dans ce dossier) |

`build/` (fichiers intermédiaires) et `sources/` (ressources téléchargées) ne sont pas enregistrés dans le dépôt. L'application n'en a pas besoin ; les scripts de `tools/`, si.

### Scripts principaux

- `tools/patterns.py`, `cloth.py`, `drape.py`, `folds.py`, `bake.py` : patrons et simulation du tissu
- `tools/pack.py`, puis `tojson.py` : mise en paquets pour l'application
- `tools/heads.py tex` : visages, coiffures, yeux, peaux
- `tools/souliers.py` : chaussures
- `tools/build_db.py` : base de logos
- `tools/shot.cjs` : captures d'écran de contrôle (Playwright)

## Droits

- Les logos, noms de clubs, de marques et de sponsors appartiennent à leurs propriétaires. Ils ne sont pas couverts par une licence de ce dépôt.
- Les corps, visages, cheveux et la base des chaussures viennent de [MakeHuman](http://www.makehumancommunity.org/) (paquet `makehuman-data` 1.1.1, AGPL-3 ; © Data Collection AB, Joel Palmius, Jonas Hauquier).
- [three.js](https://threejs.org/) et [mp4-muxer](https://github.com/Vanilagy/mp4-muxer) sont sous licence MIT.
