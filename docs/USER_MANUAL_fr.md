# PyAmIDE 1.0.0 — manuel de l'utilisateur

**Auteur:** Jarek Karaszewski · <jaroslaw.karaszewski@gmail.com>

Ce manuel existe aussi au format AmigaGuide. Le programme l'ouvre dans la langue choisie dans les
réglages (polonais, anglais, allemand, français, espagnol).

PyAmIDE est un éditeur et un environnement de développement pour écrire des programmes MicroPython sur
Amiga.

## 1. Ce qu'il faut

- un Amiga avec un 68020 ou mieux (par ex. A1200), AmigaOS 3.0 ou plus récent
- pour internet (paquets, discussion IA) : une pile TCP/IP avec `bsdsocket.library`
- pour la discussion IA en HTTPS : AmiSSL 6.2 ou plus récent, un processeur rapide et au moins 8 Mo de mémoire Fast

## 2. Installation

1. Ouvrez le tiroir `PyAmIDE-Install`.
2. Lancez `Install` (double clic ou `Execute Install` dans le Shell).
3. L'installateur ne pose aucune question. Par défaut le programme va dans `SYS:PyAmIDE` ; autre tiroir : `Execute Install Work:PyAmIDE`.

### MicroPython et AmiSSL

Le paquet PyAmIDE ne contient ni MicroPython ni AmiSSL. S'ils manquent et que l'Amiga a une pile TCP/IP en
marche, l'installateur les télécharge lui-même (jusqu'à 6 Mo) :

- MicroPython 1.28 depuis Aminet,
- AmiSSL 6 depuis Aminet ; l'installateur d'AmiSSL s'ouvre ensuite (il faut `C:Installer` des disquettes AmigaOS),
- MicroPython 1.29 depuis GitHub (seulement quand AmiSSL et l'assignation `AmiSSL:` fonctionnent).

Sans réseau, téléchargez les fichiers vous-même et placez-les dans `PyAmIDE-Install/src` avant `Install` :

| Portage | Source | Quel fichier | Enregistrer comme |
|---|---|---|---|
| 1.28 (par défaut), Fabrice Labatut | Aminet, `micropython.lha` | `micropython/micropython` | `src/micropython128` |
| 1.29, Simon Dick | GitHub, archive `.lha` | `micropython.standard` de l'archive | `src/micropython129` |

1.28 : https://aminet.net/package/dev/lang/micropython

MicroPython for AmigaOS (m68k), by Fabrice Labatut: a port of MicroPython 1.28 for AmigaOS 3.0 or higher and a 68020 or better. It includes networking, HTTPS through AmiSSL, ARexx and native AmigaOS requesters. MIT licence.

Aminet: dev/lang/micropython.lha

Source: https://github.com/OoZe1911/micropython-amiga-port

La nouvelle version du portage 1.28 apporte les nombres flottants en double précision, `time.ticks_ms()` et `ticks_us()` fonctionnels et la vérification des certificats TLS. Il lui faut AmiSSL 6.2 ou plus pour HTTPS (AmiSSL 5 ne fonctionne plus), et l'horloge de l'Amiga doit être à l'heure, sinon les certificats valides sont refusés.

1.29 : https://github.com/sidick/micropython/releases/tag/v1.29.0-amiga

AmiSSL 6 (seulement pour HTTPS ; le portage 1.28 demande 6.2 ou plus) : https://aminet.net/package/util/libs/AmiSSL-v6-OS3

Après l'installation, les mêmes fichiers peuvent être copiés directement dans `SYS:PyAmIDE/lib`. Les
fenêtres, le graphisme et `asyncio` demandent 1.29.

**Pas de pile TCP/IP ?** AmiTCP 3.0b2, gratuit, est sur Aminet :
https://aminet.net/package/comm/net/AmiTCP-bin-30b2
Décompressez-le, ouvrez le tiroir et lancez `Install_AmiTCP`. Il faut un pilote SANA-II pour la carte réseau
(ou un modem) et les adresses de votre réseau.

### Espace disque

| Quoi | Combien |
|---|---|
| PyAmIDE avec les deux portages de MicroPython | environ 2 Mo |
| AmiSSL 6 (dans `SYS:AmiSSL`) | environ 6 Mo |
| espace libre pendant l'installation avec téléchargements | environ 30 Mo |

### Langue de l'installateur

L'installateur demande d'abord la langue (polonais, anglais, allemand, français, espagnol), affiche ses
messages dans celle-ci et la règle dans PyAmIDE s'il n'y a pas encore de fichier de réglages. Dans le Shell,
`Execute Install SYS:PyAmIDE fr` (`pl`, `en`, `de`, `es`) évite la question.

### Disquette d'installation

`PyAmIDE-floppy.adf` est une disquette de 880 Ko avec l'installateur pour disque dur. Elle ne contient ni
MicroPython, ni AmiSSL, ni fichiers d'AmigaOS. Démarrez le Workbench, insérez la disquette et double-cliquez
`Install` (ou `Execute PyAmIDE:Install`). L'installateur télécharge ce qui manque ; sans réseau, il indique
quoi récupérer et où le copier (dans `SYS:PyAmIDE/lib`).

## 3. Le premier programme

PyAmIDE s'ouvre dans une fenêtre sur le Workbench. Un écran à part se choisit dans
**Fichier → Réglages** ("Automatique" signifie une fenêtre sur le Workbench).

Au démarrage un écran d'accueil sans bordure montre la version et l'auteur. Il disparaît après environ une
seconde, sur un clic ou une touche. **Aide → À propos** montre la même image. **Aide → Manuel** ouvre ce
manuel (MultiView).

1. Lancez `PyAmIDE`.
2. Tapez `print("Salut")`.
3. Appuyez sur **F5**. Le programme demande un nom de fichier et affiche le résultat dans un volet en bas
   de la fenêtre. Le volet n'apparaît que si le programme écrit quelque chose (texte ou erreur). Les
   longues lignes défilent avec le curseur sous le texte (flèches `<` `>`, glisser avec la souris) ou
   **Shift+←/→**. Après la fin, **Entrée** ouvre le REPL et **F10** ferme le volet.

### Un A1200 nu (2 Mo Chip, sans Fast RAM)

Les programmes texte, le REPL et le débogueur fonctionnent dans l'IDE comme d'habitude.

Un programme avec une fenêtre ou son propre écran (qui utilise `amigaui`, `OpenWindow` ou `OpenScreen`)
ne tient pas en mémoire à côté de l'IDE. Donc après F5 :

1. PyAmIDE demande d'enregistrer les onglets modifiés et se ferme,
2. un instant plus tard le programme démarre,
3. quand il se ferme, PyAmIDE revient avec le même fichier (rouvrez les autres onglets vous-même).

Les messages et erreurs du programme apparaissent dans une fenêtre à part "PyAmIDE output". Le débogueur
ne gère pas un programme à fenêtre sur cette configuration. Un gros programme met un moment à charger
(Amber environ une demi-minute).

La discussion IA en `https://` demande au moins 6 Mo de Fast RAM (en pratique 8 Mo). Sinon le menu **AI**
est grisé. Un modèle en `http://` (par ex. sur votre réseau) ne désactive pas le menu ; ce n'est pas
testé avec 2 Mo.

## 4. L'éditeur

- **Complétion :** commencez à taper et appuyez sur **Tab**.
- **Modèles :** tapez l'abréviation et appuyez sur **Tab**.

| Abrév. | Insère |
|---|---|
| `cls` | une classe |
| `def` | une fonction |
| `main` | le programme principal |
| `for`, `while` | des boucles |
| `try`, `with` | gestion d'erreur, lecture de fichier |
| `init` | un constructeur |
| `req` | une boîte de message |
| `lib` | un appel de bibliothèque Amiga |
| `win` | une fenêtre avec contrôles : texte, nombre, liste, curseurs, cases, palette, boutons, zoom, taille (1.29) |

- **Bulle :** laissez la souris sur une instruction Python (par ex. `print`, `os.listdir`) ; le délai se
  règle dans **Réglages → Bulle apres**, 2 s par défaut. Vous voyez la syntaxe et une description (en
  polonais ou anglais). Un clic sur la bulle ouvre une page avec un exemple dans MultiView.
- **Explorateur de symboles :** **Vue → Explorateur de symboles**. La liste couvre le fichier courant et
  les autres `*.py` de son tiroir (sans sous-tiroirs). Choisissez une entrée puis **Aller à**.
- **Après un point :** après `self.`, un objet de votre classe, votre module du même tiroir et un nom de
  classe, leurs membres sont proposés (sans héritage).
- **Fenêtres :** **Esc** ferme la fenêtre de question, les réglages, la fenêtre de remplacement et les fenêtres à liste.
- **Taille des fichiers :** la limite dépend de la mémoire Fast (64 Ko sans Fast) ; un fichier trop gros
  n'est pas chargé.
- **Sélection :** Shift + flèches, glisser avec la souris, double clic sur un mot.
- **Presse-papiers et annulation :** Ctrl-X, Ctrl-C, Ctrl-V, Ctrl-Z, Ctrl-Y.
- **Remplacer :** **Ctrl-R**, tapez le texte cherché et le remplacement, choisissez **Suivant**,
  **Remplacer** ou **Tout**.
- **Casse :** **Édition → Texte** met la sélection en minuscules ou majuscules ou l'inverse (sans
  sélection : le mot sous le curseur).
- **Docstring :** placez le curseur dans une fonction ou une classe et choisissez
  **Édition → Docstring**. Le mot "Summary." est sélectionné, taper le remplace. Le docstring du script va
  au début du fichier.
- **Barre d'outils :** de haut en bas : nouveau, ouvrir, enregistrer, annuler, rétablir, couper, copier,
  coller, chercher, remplacer, exécuter, terminal.
- **Barre du bas :** ligne, colonne, nombre de lignes et de caractères.

### Onglets et fichiers
Les fichiers ouverts sont dans la barre d'onglets. Un clic sur un nom (ou **Ctrl-T**) change d'onglet,
**×** (ou **Ctrl-W**) le ferme, `*` indique des changements non enregistrés.
**Fichier → Fichiers récents** montre les 8 derniers. Les onglets non enregistrés sont copiés environ
toutes les 30 s dans le tiroir du programme ; après un plantage l'IDE propose de les récupérer.
**Fichier → Enregistrer sous** propose le nom du fichier courant ; avant d'écraser un autre fichier existant, l'IDE demande confirmation.

### Se déplacer dans le code
- **Shift+F4** va à la définition du mot sous le curseur, **Shift+F3** montre ses utilisations.
- **Édition → Navigation et projet :** chercher et remplacer dans tous les onglets et les `*.py` du tiroir.
  Les fichiers modifiés s'ouvrent dans des onglets et sont à enregistrer.
- **Ctrl-B** pose un signet (`#`), **Ctrl-U** va au suivant.
- **Shift+F6** replie ou déplie un bloc (`+`) ; un clic juste après le numéro de ligne aussi.
- **Ctrl-/** commente ou décommente la ligne ou les lignes sélectionnées.
- La parenthèse au curseur et sa paire sont mises en évidence.

### Erreurs et débogueur
Après une erreur l'IDE va à la bonne ligne et affiche le message dans la barre du bas.
**Programme → Vérifier la syntaxe** vérifie le fichier sans l'exécuter.

Un point d'arrêt se pose avec **Ctrl-P** ou un clic sur le numéro de ligne ; **Shift+F5** lance le
débogueur. Sans point d'arrêt il s'arrête à la première ligne. Commandes dans le volet de sortie :

| Saisie | Effet |
|---|---|
| Entrée | une instruction, y compris dans les fonctions |
| `n` | ligne suivante sans entrer dans les fonctions |
| `r` | jusqu'au retour de la fonction |
| `c` | continuer jusqu'au prochain point d'arrêt |
| `v` | variables locales et globales |
| `p expression` | calculer et afficher |
| `b 12` | poser ou enlever un point d'arrêt ligne 12 |
| `l` | code autour de la ligne courante |
| `q` | quitter |

La liste complète des touches est dans l'aide intégrée (**F1**).

## 5. Menus

| Menu | Contenu |
|---|---|
| Fichier | nouveau, ouvrir, fichiers récents, enregistrer, enregistrer sous, onglets, réglages, quitter |
| Édition | annuler, rétablir, sélection, presse-papiers, chercher, remplacer, commentaires, aller à la ligne, Navigation et projet, Texte, Docstring |
| Vue | barre d'outils, terminal REPL, terminal en fenêtre, explorateur de symboles, signets et repliage |
| Modèles | morceaux de code prêts |
| Programme | exécuter, vérifier la syntaxe, déboguer, Outils (chapitre 12), point d'arrêt, choix de MicroPython 1.29 ou 1.28, explorateur d'exemples |
| Paquets | liste des bibliothèques, installation par nom ou depuis un fichier, suppression |
| AI | discussion, insertion de code, correction de la dernière erreur, nouvelle discussion |
| Aide | manuel, touches, à propos |

## 6. Exemples

Menu **Programme → Explorateur d'exemples**. Un clic sur une entrée montre la description, les besoins et
le nom du fichier. **Ouvrir** charge le code dans l'éditeur, **Exécuter** le lance tout de suite.
Si un exemple exige le portage 1.29, **Exécuter** bascule dessus ; on revient à la 1.28 dans le menu **Programme**. Les
premières lignes de chaque exemple indiquent le portage MicroPython utilisé.

| Fichier | Ce qu'il fait | Besoins |
|---|---|---|
| `editor.py` | éditeur de texte avec recherche et retour à la ligne | 1.29 |
| `paint.py` | dessin, enregistrement IFF | 1.29 |
| `modplayer.py` | lecteur MOD | 1.29, Paula, mémoire Chip |
| `iiot_dashboard.py` | graphiques de données MQTT (mode démo) | 1.29, TCP/IP et un broker pour le direct |
| `calculator.py` | calculatrice | 1.29 |
| `clock.py` | horloge | 1.29 |
| `timer.py` | chronomètre et minuteur | 1.29 |
| `iffview.py` | visionneuse d'images IFF | 1.29 |
| `filemanager.py` | gestionnaire de fichiers | 1.29 |
| `chart.py` | graphique depuis un CSV | 1.29 |
| `hexview.py` | vue hexadécimale | 1.29 |
| `mqtt_client.py` | client MQTT | TCP/IP, broker |
| `nettool.py` | DNS, balayage de ports, TCP | TCP/IP |
| `passwords.py` | gestionnaire de mots de passe (exemple, non audité) | 1.28 ou 1.29 |
| `todo.py`, `contacts.py`, `budget.py` | tâches, adresses, budget | 1.28 ou 1.29 |
| `find_in_files.py`, `duplicates.py`, `backup.py` | travail sur les fichiers | 1.28 ou 1.29 |
| `webserver.py` | serveur web | TCP/IP |
| `download.py` | téléchargement http/https | TCP/IP, AmiSSL pour https |
| `chat.py` | discussion sur le réseau local | TCP/IP, second ordinateur |
| `ntp_clock.py` | heure depuis internet | TCP/IP |
| `sysinfo.py` | informations sur l'ordinateur | 1.28 ou 1.29 |
| `unitconv.py` | convertisseur d'unités | 1.28 ou 1.29 |
| `csvview.py`, `jsonview.py`, `logview.py` | visionneuses CSV, JSON et journaux | 1.29 |
| `diskusage.py` | ce qui occupe le disque | 1.29 |
| `renamer.py` | renommer beaucoup de fichiers | 1.28 ou 1.29 |
| `calendar_view.py`, `snake.py`, `mines.py` | calendrier, serpent, démineur | 1.29 |

### IoT

| Fichier | Ce qu'il fait | Besoins |
|---|---|---|
| `modbus_client.py` | lire et écrire des registres Modbus TCP | TCP/IP, appareil ou simulateur |
| `modbus_server.py` | simulateur d'appareil Modbus TCP | TCP/IP |
| `sensor_logger.py` | données MQTT vers un CSV avec alarmes | TCP/IP, broker |
| `thermostat.py` | thermostat de zones de chauffage (données simulées) | 1.29 |
| `tasmota.py` | prises et relais Tasmota | TCP/IP, appareil |
| `rest_sensor.py` | mesures de l'Amiga en JSON par HTTP | TCP/IP |
| `host_monitor.py` | vérifie que les appareils du réseau répondent | TCP/IP |
| `lora_decoder.py` | décodeur de données LoRaWAN (Cayenne LPP) | 1.28 ou 1.29 |
| `gps_nmea.py` | position GPS depuis un fichier ou le port série | 1.28 ou 1.29 |

## 7. Ce qui vient de MicroPython et de PyAmIDE

Tout ce que les exemples importent n'appartient pas à MicroPython.

| Module | Origine | Rôle |
|---|---|---|
| `time`, `sys`, `os`, `gc`, `socket`, `struct` et autres modules standard | portage MicroPython | Python ordinaire |
| `amiga`, `_amiga` | portage MicroPython 1.29 | accès aux bibliothèques et à la mémoire Amiga |
| `amigalite` | **PyAmIDE** | remplaçant léger de `amiga`, charge plus vite |
| `amigaui` | **PyAmIDE** | fenêtres, menus et événements simples |

`amigaui` et `amigalite` sont écrits en Python, sans assembleur ni C. Ils demandent MicroPython 1.29. Dans
le paquet ils sont compilés en `amigaui.mpy` et `amigalite.mpy`.

Un exemple qui en a besoin le dit dans son en-tête.

Les programmes lancés depuis PyAmIDE trouvent ces bibliothèques tout seuls. Votre programme lancé hors de
PyAmIDE a besoin des deux fichiers `.mpy` dans son tiroir (le tiroir `examples` les a déjà). `amigaui`
demande `amigalite`.

Dans votre programme `import amiga` marche avec le seul portage 1.29. `import amigalite as amiga` démarre
plus vite mais demande le fichier de PyAmIDE ; les fonctions hors de sa liste sont chargées depuis
`amiga`.

## 8. Bibliothèques

Menu **Paquets → Liste des bibliothèques** : choisissez une entrée et appuyez sur **Installer**.
**Autre nom** permet de saisir un paquet hors liste. Les bibliothèques viennent de micropython-lib ;
toutes n'ont pas été testées sur Amiga.

## 9. Discussion IA

1. **F7** ouvre la discussion.
2. Tapez une question et appuyez de nouveau sur **F7**.
3. **F9** insère le code de la réponse dans le programme. Une fenêtre montre d'abord les changements : les
   lignes `-` disparaîtront, les lignes `+` seront ajoutées. **Appliquer** valide, **Annuler** abandonne.

**AI → Corriger la dernière erreur** (ou le bouton **[ IA : corriger ]** dans l'en-tête du volet de
sortie) envoie l'erreur de la dernière exécution à la discussion.

Le modèle par défaut est gratuit (OVHcloud, 2 questions par minute). Un autre se règle dans
**Fichier → Réglages**. La question part avec le code vers le serveur choisi.

**Le modèle gratuit sans clé** (serveur `.ovh.`, champ clé vide) accepte jusqu'à 1000 caractères. L'IDE
n'envoie alors que la dernière question et joint le code s'il a jusqu'à 600 caractères (fichier entier ou
bloc sélectionné). La conversation précédente n'est pas envoyée. Avec une clé la limite ne s'applique pas.

**Fichier → Réglages → Code de l'IA** choisit où insérer le code : demander, au début du fichier ou après
le bloc du curseur.

### Profils de modèles et application entière
Dans les **Réglages** le champ **Profil** garde jusqu'à 8 modèles. Nouveau : appuyez sur `+`, saisissez
adresse, nom et clé, puis **Valider**. `-` supprime le profil choisi.

**AI → Créer une application** demande une description, puis montre la liste des fichiers et demande un
tiroir (un simple nom va dans `projekty/` à côté du programme). L'IDE n'écrase pas un tiroir existant.
**AI → Créer les fichiers de la réponse** enregistre à nouveau depuis la dernière réponse.

### Couleurs
**Réglages → Couleurs** : Auto, Système, Sombre, Clair. Les thèmes agissent dès 16 couleurs d'écran,
pleinement dès 256.

## 10. Terminal REPL et sortie du programme

**F10** (ou **Vue → Terminal REPL**) ouvre MicroPython en bas de la fenêtre. Un clic dans le terminal lui
donne le clavier, un clic dans le texte revient à l'éditeur. Glissez la barre "REPL" pour changer la
hauteur. **F10** cache le terminal, Python continue et garde les variables. Après avoir quitté Python
(Ctrl-D) **Entrée** le relance. **Vue → Terminal en fenêtre** le place dans sa propre fenêtre.

## 11. Quand quelque chose ne marche pas

| Symptôme | Que faire |
|---|---|
| discussion : "https demande AmiSSL 5/6" | installez AmiSSL, vérifiez l'assignation `AmiSSL:` |
| la discussion attend longtemps | sur un A1200 nu HTTPS ne marche pratiquement pas |
| "Pas de presse-papiers" | il faut `DEVS:clipboard.device` et l'assignation `CLIPS:` |
| "SYS:Utilities/MultiView absent" | la bulle ouvre l'aide avec MultiView du Workbench |
| un programme à fenêtre ne démarre pas | choisissez MicroPython 1.29 |

## 12. Outils et projets

Menu **Programme → Outils**. Chaque outil travaille sur le fichier ouvert dans l'éditeur et l'IDE revient
quand on le ferme. Ils marchent sur un A1200 nu. Leurs fenêtres parlent la langue choisie dans les réglages.

| Outil | Rôle |
|---|---|
| Projet | New, Open, Docs, Version, Package |
| Concepteur de fenêtres | placer boutons, textes, champs et cases à la souris ; Make code enregistre le programme |
| Éditeur graphique | dessin sur son propre écran avec sa palette, images d'animation, enregistrement en .py |
| Historique du fichier | les 5 dernières versions d'un fichier, comparaison et restauration |
| Mesure de vitesse | temps des fonctions d'un programme ; Return ferme le résultat |
| Empaqueter le programme | un tiroir prêt à donner, avec MicroPython et une icône |

### Projet

Choisissez le type (Console, Window, Game, IoT) et appuyez sur **New**. Un tiroir est créé :

| Élément | Contenu |
|---|---|
| `main.py` | démarrage du programme |
| `app/` | modules et numéro de version |
| `tests/` | vérifications, lancées avec F5 |
| `docs/` | documentation |
| `project.ini`, `README.md`, `CHANGELOG.md` | description et historique |

**Docs** crée `docs/API.md` à partir des docstrings. **Version** demande le nouveau numéro et la
description du changement. **Package** crée un paquet. La compression LhA demande `C:LhA`.

## 13. Licence

PyAmIDE est publié sous licence MIT, © 2026 Jarek Karaszewski. Le texte complet se trouve dans le fichier `LICENSE` à côté du programme. Les portages de MicroPython et AmiSSL ne font pas partie du paquet et gardent leurs propres licences.

## Auteur

PyAmIDE est écrit par Jarek Karaszewski. Une idée ou un bogue ? Écrivez-moi, chaque remarque aide à améliorer PyAmIDE : <jaroslaw.karaszewski@gmail.com>
