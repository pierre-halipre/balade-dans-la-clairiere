<pre>
===============================================================================
                           Balade dans la clairière
                          Documentation du jeu vidéo
                Version 1 créée en 2023 et mise à jour en 2026
===============================================================================

<span id="Table des matières">Table des matières</span>
------------------

  <a href="#1">1. À propos</a>
  <a href="#2">2. Installation</a>
    <a href="#2.1">2.1. Préambule</a>
    <a href="#2.2">2.2. Pour jouer</a>
    <a href="#2.3">2.3. Pour développer</a>
  <a href="#3">3. Fonctionnement</a>
    <a href="#3.1">3.1. Synopsis</a>
    <a href="#3.2">3.2. Fenêtre</a>
    <a href="#3.3">3.3. Interface</a>
    <a href="#3.4">3.4. Règles</a>
  <a href="#4">4. Instructions</a>
    <a href="#4.1">4.1. Chargement</a>
    <a href="#4.2">4.2. Personnalisation</a>
    <a href="#4.3">4.3. Menu</a>
    <a href="#4.4">4.4. Session</a>
    <a href="#4.5">4.5. Pause</a>
    <a href="#4.6">4.6. Fin</a>
  <a href="#5">5. Licences et attributions</a>
    <a href="#5.1">5.1. Code source et scripts</a>
    <a href="#5.2">5.2. Ressources</a>
    <a href="#5.3">5.3. Fichier exécutable</a>
    <a href="#5.4">5.4. Annexes et présent document</a>
  <a href="#6">6. Informations utiles</a>

  <span id="1"><a href="#Table des matières">1. À propos</a></span>
  ===========

« Balade dans la clairière » est un :
– jeu vidéo d’habileté ;
– programme développé en Python avec pygame-ce pour Windows.

  <span id="2"><a href="#Table des matières">2. Installation</a></span>
  ===============

    <span id="2.1"><a href="#Table des matières">2.1. Préambule</a></span>
    --------------

Récupérez sur votre ordinateur le dossier :
– par téléchargement puis décompression de l’archive à l’adresse
  <a href="https://github.com/pierre-halipre/balade-dans-la-clairiere/archive/refs/tags/v1.zip">&lt;https://github.com/pierre-halipre/balade-dans-la-clairiere/archive/refs/</a>
  <a href="https://github.com/pierre-halipre/balade-dans-la-clairiere/archive/refs/tags/v1.zip">tags/v1.zip&gt;</a> ;
– nommé « balade-dans-la-clairiere-1 » ;
– à ouvrir pour accéder aux fichiers :
  – d’image,
  – de licences et d’attributions ;
– contenant les dossiers suivants :
  – « src » avec le code source,
  – « scripts » avec les scripts,
  – « res » avec les ressources,
  – « docs » avec les annexes du présent document.

    <span id="2.2"><a href="#Table des matières">2.2. Pour jouer</a></span>
    ---------------

Récupérez sur votre ordinateur le fichier exécutable :
– par téléchargement à l’adresse
  <a href="https://github.com/pierre-halipre/balade-dans-la-clairiere/releases/download/v1/balade_dans_la_clairiere.exe">&lt;https://github.com/pierre-halipre/balade-dans-la-clairiere/releases/</a>
  <a href="https://github.com/pierre-halipre/balade-dans-la-clairiere/releases/download/v1/balade_dans_la_clairiere.exe">download/v1/balade_dans_la_clairiere.exe&gt;</a> ;
– nommé « balade_dans_la_clairiere.exe » ;
– à exécuter pour jouer au jeu vidéo ;
– pouvant d’abord être signalé à l’exécution comme programme non reconnu :
  – par le système d’exploitation,
  – avec la possibilité de confirmer l’exécution.

La configuration indicative est la suivante :
– le système d’exploitation Windows 10 64 bits ou ultérieur ;
– un processeur x64 de 2 GHz au minimum ;
– une mémoire vive disponible de 40 Mo au minimum ;
– un espace disque disponible de 59 Mo au minimum réparti comme suit :
  – 20 Mo pour le téléchargement,
  – 39 Mo dans le dossier temporaire pour l’exécution ;
– une définition d’écran de 800 pixels par 600 pixels au minimum ;
– des haut-parleurs ou un casque facultatifs pour les sons ;
– une souris ou un pavé tactile obligatoire ;
– un clavier facultatif pour la personnalisation ;
– les bibliothèques Microsoft Visual C++ v14 Redistributable 14.51.36247.0 :
  – ou ultérieures,
  – par installation après téléchargement à l’adresse
    <a href="https://aka.ms/vs/18/release/14.51.36247/VC_Redist.x64.exe">&lt;https://aka.ms/vs/18/release/14.51.36247/VC_Redist.x64.exe&gt;</a>.

    <span id="2.3"><a href="#Table des matières">2.3. Pour développer</a></span>
    --------------------

Les prérequis sont les suivants :
– le système d’exploitation Windows 10 64 bits ou ultérieur ;
– l’installation de Python 3.15.0 :
  – par téléchargement à l’adresse
    <a href="https://www.python.org/downloads/release/python-3150/">&lt;https://www.python.org/downloads/release/python-3150/&gt;</a>,
  – via le fichier correspondant à l’installateur Windows,
  – compatible avec l’architecture de votre ordinateur,
  – avec l’ajout de Python à la variable d’environnement « PATH » ;
– une connexion à l’internet pour l’installation de l’environnement virtuel.

Le dossier « src » contient :
– le module Python « main.py » comme point d’entrée du programme ;
– les modules Python utilisés par « main.py ».

Le dossier « scripts » contient les fichiers de commandes suivants :
– « install.bat » pour installer l’environnement virtuel ;
– à utiliser après l’installation de l’environnement virtuel :
  – « open.bat » pour ouvrir l’environnement de développement intégré IDLE,
  – « lint.bat » pour analyser le code source,
  – « run.bat » pour exécuter le programme,
  – « build.bat » pour construire le fichier exécutable ;
– « clean.bat » pour supprimer le cas échéant :
  – l’environnement virtuel,
  – les éléments créés lors de la construction du fichier exécutable.

Les fichiers de commandes s’exécutent :
– dans une invite de commandes à ouvrir dans le dossier « scripts » ;
– par saisie de leur nom de fichier ;
– en affichant dans l’invite de commandes ouverte :
  – les opérations réalisées,
  – l’emplacement des éléments éventuellement créés.

Les principaux éléments de l’environnement virtuel sont les suivants :
– la bibliothèque pygame-ce 2.5.8 ;
– les outils :
  – pycodestyle 2.15.0,
  – Pylint 4.1.3,
  – PyInstaller 6.22.3.

  <span id="3"><a href="#Table des matières">3. Fonctionnement</a></span>
  =================

    <span id="3.1"><a href="#Table des matières">3.1. Synopsis</a></span>
    -------------

Une sorcière s’en va dans la forêt.
En route pour une balade dans la clairière !
En plus, de jolis papillons voltigent dans les parages.
Voilà l’occasion d’en attraper un maximum !
Par contre, d’étranges champignons poussent par terre.
Impossible de s’arrêter pile sur eux !
Et puis, de vilaines chauves-souris rôdent dans le coin.
Attention à ne pas trop en attraper par mégarde !
La sorcière chevauche son balai magique.
À vous de la faire voler maintenant !

<img src="./docs/SCREENSHOT_readme_3_1.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_3_1.png ».)"/>

    <span id="3.2"><a href="#Table des matières">3.2. Fenêtre</a></span>
    ------------

Le programme :
– s’ouvre dans une fenêtre :
  – au milieu de l’écran,
  – non redimensionnable,
  – avec une barre de titre pouvant réduire la fenêtre et fermer le programme,
  – avec des bordures ;
– commence par le chargement suivi de la personnalisation.

L’intérieur de la fenêtre :
– exclut la barre de titre et les bordures ;
– occupe les trois quarts de la hauteur de l’écran ;
– a un rapport largeur sur hauteur d’environ cinq huitièmes.

    <span id="3.3"><a href="#Table des matières">3.3. Interface</a></span>
    --------------

L’interface :
– est affichée à l’intérieur de la fenêtre après la personnalisation ;
– est composée :
  – de cinq boutons placés à l’horizontale en bas de l’intérieur de la fenêtre,
  – d’un cadre sur le reste de l’intérieur de la fenêtre,
  – de la zone de la partie à l’intérieur du cadre ;
– a des éléments cliquables avec un :
  – clic gauche de la souris,
  – appui sur le pavé tactile ;
– possède les statuts suivants :
  – menu correspondant à une partie jouée automatiquement,
  – session correspondant à la partie en cours,
  – pause correspondant à la partie suspendue,
  – fin correspondant à la partie terminée ;
– conserve le même agencement durant tous les statuts.

La zone de la partie :
– représente la clairière ;
– est composée d’une grille de cinq lignes et de trois colonnes ;
– forme des cases :
  – délimitées visuellement,
  – cliquables seulement durant la partie en cours.

Le cadre :
– représente la forêt sur son contour ;
– peut selon le statut :
  – être grisé y compris la zone de la partie,
  – avoir des textes affichés dessus y compris la zone de la partie.

Chacun des boutons :
– est identifiable par sa position à partir de la gauche ;
– est nommé dans le présent document par le numéro associé à sa position ;
– est par défaut actif ;
– est cliquable :
  – à condition d’être actif,
  – pour remplir sa fonction ;
– a pour libellé selon sa fonction :
  – soit le choix actuel parmi ses options,
  – soit l’action à déclencher,
  – soit l’indication associée.

Le bouton numéro 1 a pour fonction selon le statut :
– soit de changer le mode parmi normal et dur et facile en :
  – proposant respectivement les options « NORMAL » et « DUR » et « FACILE »,
  – passant d’une option à la suivante dans l’ordre indiqué et en boucle,
  – étant par défaut sur le choix « NORMAL »,
  – étant actif,
  – ne conservant pas le choix actuel après la fermeture du programme ;
– soit d’afficher le nombre de vies restantes :
  – par une indication,
  – en étant inactif.

Les boutons numéro 2 et numéro 5 :
– ont pour fonction de changer le statut ou de fermer le programme ;
– proposent des actions différentes selon le statut.

Le bouton numéro 3 :
– a pour fonction de changer l’état entre allumé et éteint de la musique ;
– propose respectivement les options « ALLUMÉ » et « ÉTEINT » ;
– passe en boucle d’une option à l’autre ;
– est par défaut sur le choix « ALLUMÉ » ;
– ne conserve pas le choix actuel après la fermeture du programme.

Le bouton numéro 4 :
– a pour fonction de changer la langue entre le français et l’anglais ;
– propose respectivement les options « FRANÇAIS » et « ANGLAIS » ;
– passe en boucle d’une option à l’autre ;
– est par défaut sur le choix « FRANÇAIS » ;
– ne conserve pas le choix actuel après la fermeture du programme.

Les libellés des boutons et les textes précisés dans le présent document :
– correspondent à ceux de l’option « FRANÇAIS » du bouton numéro 4 ;
– sont traduits lors d’un passage à l’option « ANGLAIS » du bouton numéro 4.

    <span id="3.4"><a href="#Table des matières">3.4. Règles</a></span>
    -----------

Les personnages du jeu vidéo sont les suivants :
– la sorcière à faire voler ;
– les papillons à attraper ;
– les chauves-souris à ne pas attraper ;
– les champignons à observer pour ne pas tenter de s’arrêter sur eux.

Les papillons et les chauves-souris :
– apparaissent à répétition sur la zone de la partie comme suit :
  – arrivée par l’une des extrémités d’une ligne ou d’une colonne,
  – traversée progressive des cases de la ligne ou de la colonne,
  – sortie par l’autre extrémité de la ligne ou de la colonne ;
– disparaissent :
  – soit en étant attrapés par la sorcière durant leur traversée,
  – soit à leur sortie ;
– se déplacent à une vitesse croissante avec la marque.

Les champignons :
– apparaissent directement sur l’une des cases à l’exception de :
  – celle occupée par la sorcière,
  – celles déjà occupées par un champignon,
  – celle cliquée pour faire voler la sorcière ;
– restent immobiles sur leur case ;
– disparaissent de leur case au bout d’un moment ;
– sont en nombre croissant avec la marque.

La sorcière :
– occupe initialement la case centrale ;
– attrape automatiquement les papillons et les chauves-souris en :
  – se trouvant sur une case occupée même partiellement par l’un d’eux,
  – n’étant pas déjà en train d’en attraper d’autres,
  – n’étant pas en train de voler ;
– vole sur son balai magique après un clic sur une case :
  – devant être différente de la sienne et de celles des champignons,
  – en n’étant pas déjà en train de voler,
  – en n’étant pas en train d’attraper les papillons et les chauves-souris,
  – en parcourant à vol d’oiseau la distance jusqu’à la case cliquée,
  – en ne s’arrêtant pas sur les champignons rencontrés,
  – en s’arrêtant sur la case cliquée ;
– met un moment :
  – soit à attraper les papillons et les chauves-souris,
  – soit à voler sur son balai magique.

Concernant le déroulement :
– la marque :
  – est initialement de zéro point,
  – n’est affichée qu’une fois la partie terminée ;
– les vies :
  – sont initialement au nombre de trois,
  – une fois au nombre de zéro terminent la partie ;
– aucune victoire n’est possible ;
– un clic sur une case ne permettant pas de faire voler la sorcière :
  – n’a pas d’effet,
  – n’est pas mis en attente ;
– l’objectif est :
  – d’augmenter la marque d’un maximum de points,
  – de perdre les trois vies le plus tard possible ;
– en mode normal :
  – un papillon fait augmenter la marque d’un point en étant attrapé,
  – une chauve-souris fait perdre une vie en étant attrapée ;
– en mode dur :
  – les papillons ne sont pas présents,
  – une chauve-souris fait augmenter la marque d’un point après sa sortie,
  – une chauve-souris fait perdre une vie en étant attrapée ;
– en mode facile :
  – les chauves-souris ne sont pas présentes,
  – un papillon fait augmenter la marque d’un point en étant attrapé,
  – un papillon fait perdre une vie après sa sortie ;
– le temps d’une partie est d’environ une minute :
  – jusqu’à la perte des trois vies,
  – avec une marque moyenne d’une trentaine de points,
  – dans chacun des modes.

  <span id="4"><a href="#Table des matières">4. Instructions</a></span>
  ===============

    <span id="4.1"><a href="#Table des matières">4.1. Chargement</a></span>
    ---------------

À l’intérieur de la fenêtre :
– le nom du jeu vidéo est affiché en haut ;
– un sablier est affiché au milieu ;
– la mention de droit d’auteur du jeu vidéo est affichée en bas.

<img src="./docs/SCREENSHOT_readme_4_1.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_4_1.png ».)"/>

Patientez :
– quelques secondes ;
– jusqu’à l’ouverture d’une boîte de dialogue.

    <span id="4.2"><a href="#Table des matières">4.2. Personnalisation</a></span>
    ---------------------

Une boîte de dialogue s’ouvre en :
– proposant de personnaliser les personnages du jeu vidéo ;
– demandant de choisir d’accepter ou de refuser.

Choisissez :
– soit d’accepter pour ouvrir une nouvelle boîte de dialogue permettant de :
  – consulter l’aide et les consignes associées à la personnalisation,
  – personnaliser le nom et l’image des personnages du jeu vidéo ;
– soit de refuser pour conserver les personnages du jeu vidéo par défaut.

La personnalisation :
– est proposée à chaque exécution du programme ;
– n’est pas conservée après la fermeture du programme.

Patientez :
– quelques secondes ;
– jusqu’à l’affichage du menu à l’intérieur de la fenêtre.

    <span id="4.3"><a href="#Table des matières">4.3. Menu</a></span>
    ---------

Durant l’affichage du menu :
– le cadre est grisé ;
– « BALADE DANS LA CLAIRIÈRE » est affiché en haut du cadre ;
– le synopsis :
  – est affiché au milieu du cadre,
  – contient entre autres le nom des personnages du jeu vidéo ;
– le libellé du bouton :
  – numéro 2 est « JOUER »,
  – numéro 5 est « QUITTER » ;
– une partie est jouée automatiquement :
  – en arrière-plan comme démonstration,
  – dans le mode correspondant au choix actuel du bouton numéro 1 ;
– la musique est lancée.

<img src="./docs/SCREENSHOT_readme_4_3.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_4_3.png ».)"/>

Cliquez sur le bouton :
– numéro 1 pour changer le mode de la partie ;
– numéro 2 pour commencer une nouvelle partie ;
– numéro 3 pour changer l’état de la musique ;
– numéro 4 pour changer la langue ;
– numéro 5 pour fermer le programme.

    <span id="4.4"><a href="#Table des matières">4.4. Session</a></span>
    ------------

Durant l’affichage de la session :
– le cadre n’est pas grisé ;
– le libellé du bouton :
  – numéro 1 est le nombre en chiffres de vies restantes suivi de « VIE(S) »,
  – numéro 2 est « PAUSE »,
  – numéro 5 est « ARRÊTER » ;
– le temps de la partie s’écoule ;
– la partie est en cours ;
– la musique est lancée.

<img src="./docs/SCREENSHOT_readme_4_4.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_4_4.png ».)"/>

Cliquez sur :
– une case pour tenter de faire voler la sorcière ;
– le bouton :
  – numéro 2 pour suspendre la partie,
  – numéro 3 pour changer l’état de la musique,
  – numéro 4 pour changer la langue,
  – numéro 5 pour arrêter la partie et aller au menu.

    <span id="4.5"><a href="#Table des matières">4.5. Pause</a></span>
    ----------

Durant l’affichage de la pause :
– le cadre est grisé ;
– « PARTIE EN PAUSE » est affiché en haut du cadre ;
– le libellé du bouton :
  – numéro 1 est le nombre en chiffres de vies restantes suivi de « VIE(S) »,
  – numéro 2 est « REPRISE »,
  – numéro 5 est « ARRÊTER » ;
– le temps de la partie ne s’écoule pas ;
– la partie est suspendue ;
– la musique est coupée.

<img src="./docs/SCREENSHOT_readme_4_5.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_4_5.png ».)"/>

Cliquez sur le bouton :
– numéro 2 pour reprendre la partie ;
– numéro 3 pour changer l’état de la musique ;
– numéro 4 pour changer la langue ;
– numéro 5 pour arrêter la partie et aller au menu.

    <span id="4.6"><a href="#Table des matières">4.6. Fin</a></span>
    --------

Durant l’affichage de la fin :
– le cadre est grisé ;
– « PARTIE TERMINÉE » est affiché en haut du cadre ;
– la marque de la partie est affichée au milieu du cadre ;
– le mode de la partie est affiché en bas du cadre ;
– le libellé du bouton :
  – numéro 2 est « REJOUER »,
  – numéro 5 est « RETOUR » ;
– le temps de la partie ne s’écoule pas ;
– la partie est terminée ;
– la musique est coupée.

<img src="./docs/SCREENSHOT_readme_4_6.png" alt="(Voir dans le dossier « docs » le fichier « SCREENSHOT_readme_4_6.png ».)"/>

Cliquez sur le bouton :
– numéro 1 pour changer le mode de la prochaine partie ;
– numéro 2 pour commencer une nouvelle partie ;
– numéro 3 pour changer l’état de la musique ;
– numéro 4 pour changer la langue ;
– numéro 5 pour aller au menu.

  <span id="5"><a href="#Table des matières">5. Licences et attributions</a></span>
  ===========================

    <span id="5.1"><a href="#Table des matières">5.1. Code source et scripts</a></span>
    ---------------------------

Les fichiers suivants sont distribués sous licence GPL-3.0-or-later :
– modules Python du code source ;
– fichiers de commandes des scripts.

    <span id="5.2"><a href="#Table des matières">5.2. Ressources</a></span>
    ---------------

Le dossier « res » contient des ressources qualifiées :
– soit de dérivées ;
– soit d’originales.

Les ressources dérivées :
– ont pour origine des ressources tierces réparties en :
  – images,
  – sons,
  – police de caractères ;
– correspondent à des ressources tierces :
  – provenant d’une ou de plusieurs origines,
  – conservant chacune ses conditions de licence ;
– sont distribuées chacune selon les conditions de licence de :
  – soit son origine,
  – soit chacune de ses origines.

Les origines des images dérivées sont les suivantes :
– « UI elements » par Michele Bucelli (Buch)
  <a href="https://opengameart.org/users/buch">&lt;https://opengameart.org/users/buch&gt;</a> à l’adresse
  <a href="https://opengameart.org/content/ui-elements">&lt;https://opengameart.org/content/ui-elements&gt;</a> sous licence CC-BY-3.0 pour :
  – « button_frame.png » en 2023 après découpage et réorganisation ;
– « Magic - Pixel Art » par Zuhal (peony) à l’adresse
  <a href="https://opengameart.org/content/magic-pixel-art">&lt;https://opengameart.org/content/magic-pixel-art&gt;</a> sous licence CC-BY-3.0
  pour :
  – « button_mode.png » en 2023 après découpage et réorganisation ;
– « Heart Bar » par ArtBIT à l’adresse
  <a href="https://opengameart.org/content/heart-bar">&lt;https://opengameart.org/content/heart-bar&gt;</a> sous licence CC0-1.0 pour :
  – « button_lives.png » en 2026 après découpage et réorganisation ;
– « Application Silk Icon Set 1.3 » par Mark James à l’adresse
  <a href="https://opengameart.org/content/application-silk-icon-set-13">&lt;https://opengameart.org/content/application-silk-icon-set-13&gt;</a> sous licence
  CC-BY-3.0 pour :
  – « button_control.png » en 2023 après découpage et réorganisation,
  – « button_music.png » en 2023 après découpage et réorganisation,
  – « button_menu.png » en 2023 après découpage et réorganisation ;
– « Pixel Europe » par AV Reference à l’adresse
  <a href="https://opengameart.org/content/pixel-europe">&lt;https://opengameart.org/content/pixel-europe&gt;</a> sous licence CC0-1.0 pour :
  – « button_language.png » en 2023 après découpage et réorganisation ;
– « 16x16 Forest Tiles » par Lanea Zimmerman (Sharm) et Carl Olsson (surt) et
  Beast à l’adresse <a href="https://opengameart.org/content/16x16-forest-tiles">&lt;https://opengameart.org/content/16x16-forest-tiles&gt;</a> sous
  licence CC-BY-4.0 pour :
  – « tree.png » en 2026 après découpage et réorganisation,
  – « dirt.png » en 2026 après découpage et réorganisation ;
– « Witch on Broomstick » par Svetlana Kushnariova (Cabbit)
  <a href="mailto:lana-chan@yandex.ru">&lt;lana-chan@yandex.ru&gt;</a> et Jordan Irwin (AntumDeluge) à l’adresse
  <a href="https://opengameart.org/content/witch-on-broomstick">&lt;https://opengameart.org/content/witch-on-broomstick&gt;</a> sous licence CC-BY-4.0
  pour :
  – « witch.png » en 2023 après découpage et réorganisation,
  – « icon.ico » en 2023 après découpage et redimensionnement et conversion ;
– « Butterfly » par Jordan Irwin (AntumDeluge) à l’adresse
  <a href="https://opengameart.org/content/butterfly">&lt;https://opengameart.org/content/butterfly&gt;</a> sous licence CC-BY-3.0 pour :
  – « butterfly.png » en 2023 après découpage et réorganisation ;
– « (24x32 characters, 16x16 tiles) » par Svetlana Kushnariova (Cabbit)
  <a href="mailto:lana-chan@yandex.ru">&lt;lana-chan@yandex.ru&gt;</a> à l’adresse
  <a href="https://opengameart.org/content/24x32-characters-16x16-tiles">&lt;https://opengameart.org/content/24x32-characters-16x16-tiles&gt;</a> sous licence
  CC-BY-3.0 pour :
  – « bat.png » en 2026 après découpage et réorganisation ;
– « 24x32 characters with faces (big pack) » par Svetlana Kushnariova (Cabbit)
  <a href="mailto:lana-chan@yandex.ru">&lt;lana-chan@yandex.ru&gt;</a> à l’adresse
  <a href="https://opengameart.org/content/24x32-characters-with-faces-big-pack">&lt;https://opengameart.org/content/24x32-characters-with-faces-big-pack&gt;</a> sous
  licence CC-BY-3.0 pour :
  – « mushroom.png » en 2026 après découpage et réorganisation ;
– « LPC explosions » par Tim (theidiotmachine) à l’adresse
  <a href="https://opengameart.org/content/lpc-explosions">&lt;https://opengameart.org/content/lpc-explosions&gt;</a> sous licence CC0-1.0 pour :
  – « magic.png » en 2023 après découpage et réorganisation.

Les origines des sons dérivés sont les suivantes :
– « In the Mountains (Adventure Theme) » par Ted Kerr 2018 (Wolfgang_) à
  l’adresse <a href="https://opengameart.org/content/in-the-mountains-adventure-theme">&lt;https://opengameart.org/content/in-the-mountains-adventure-theme&gt;</a>
  sous licence CC-BY-3.0 pour :
  – « menu.mp3 » en 2026 après raccourcissement et conversion ;
– « 8-Bit Cave Loop » par Wolfgang_ à l’adresse
  <a href="https://opengameart.org/content/8-bit-cave-loop">&lt;https://opengameart.org/content/8-bit-cave-loop&gt;</a> sous licence CC0-1.0 pour :
  – « session.mp3 » en 2026 après raccourcissement et conversion.

L’origine de la police de caractères dérivée est la suivante :
– « DPComic Crowned » par RacieB et codeman38 à l’adresse
  <a href="https://fontstruct.com/fontstructions/show/1566189/dpcomic-crowned">&lt;https://fontstruct.com/fontstructions/show/1566189/dpcomic-crowned&gt;</a> sous
  licence CC-BY-3.0 pour :
  – « font.ttf » en 2026 sans modification.

Les ressources originales :
– correspondent aux fichiers suivants :
  – « title.png »,
  – « copyright.png » ;
– sont distribuées sous licence GPL-3.0-or-later.

    <span id="5.3"><a href="#Table des matières">5.3. Fichier exécutable</a></span>
    -----------------------

Le fichier exécutable :
– inclut des éléments sous leurs propres conditions de licence ;
– est distribué sous licence GPL-3.0-or-later.

Les éléments inclus dans le fichier exécutable sont les suivants :
– modules Python du code source :
  – compilés en code à octets,
  – sous licence GPL-3.0-or-later ;
– ressources :
  – extraites chacune dans un fichier distinct lors de l’exécution,
  – conservant leurs conditions de licence ;
– Python 3.15.0 à l’adresse
  <a href="https://www.python.org/downloads/release/python-3150/">&lt;https://www.python.org/downloads/release/python-3150/&gt;</a> sous licence
  PSF-2.0 ;
– dépendances de Python 3.15.0 suivantes :
  – bzip2 sous licence bzip2-1.0.6,
  – libffi sous licence MIT,
  – liblzma sous licence 0BSD,
  – libmpdec sous licence BSD-2-Clause,
  – LibTomMath sous licence Unlicense,
  – OpenSSL sous licence Apache-2.0,
  – pyzstd sous licence BSD-3-Clause,
  – Tcl sous licence TCL,
  – Tk sous licence TCL,
  – zlib-ng sous licence Zlib,
  – Zstandard sous licence BSD-3-Clause ;
– pygame-ce 2.5.8 à l’adresse <a href="https://pypi.org/project/pygame-ce/2.5.8/">&lt;https://pypi.org/project/pygame-ce/2.5.8/&gt;</a> sous
  licence LGPL-2.1-or-later ;
– dépendances de pygame-ce 2.5.8 suivantes :
  – FreeType sous licence FTL,
  – HarfBuzz sous licence MIT,
  – libjpeg-turbo sous licence IJG,
  – libxmp sous licence MIT,
  – Ogg sous licence BSD-3-Clause,
  – Opus sous licence BSD-3-Clause,
  – opusfile sous licence BSD-3-Clause,
  – PNG sous licence libpng-2.0,
  – PortMidi sous licence MIT,
  – SDL sous licence Zlib,
  – SDL_image sous licence Zlib,
  – SDL_mixer sous licence Zlib,
  – SDL_ttf sous licence Zlib,
  – TIFF sous licence libtiff,
  – TiMidity à l’adresse
    <a href="https://github.com/libsdl-org/SDL_mixer/releases/tag/release-2.8.2">&lt;https://github.com/libsdl-org/SDL_mixer/releases/tag/release-2.8.2&gt;</a> sous
    licence GPL-2.0-or-later,
  – WavPack sous licence BSD-3-Clause,
  – WebP sous licence BSD-3-Clause,
  – zlib sous licence Zlib ;
– PyInstaller 6.22.3 à l’adresse <a href="https://pypi.org/project/pyinstaller/6.22.3/">&lt;https://pypi.org/project/pyinstaller/6.22.3/&gt;</a>
  sous licence GPL-2.0-or-later WITH Bootloader-exception.

La reconstruction du fichier exécutable est possible comme suit :
– exécution du fichier de commandes « install.bat » ;
– modification éventuelle de pygame-ce 2.5.8 :
  – selon la procédure décrite à l’adresse
    <a href="https://pypi.org/project/pygame-ce/2.5.8/">&lt;https://pypi.org/project/pygame-ce/2.5.8/&gt;</a>,
  – via l’archive du code source de pygame-ce 2.5.8 dans le dossier « docs »,
  – en remplacement de la version installée dans l’environnement virtuel ;
– exécution du fichier de commandes « build.bat ».

Les mentions suivantes concernent FreeType et libjpeg-turbo :
– « Portions of this software are copyright © 2021, 2023 The FreeType Project
  (www.freetype.org).  All rights reserved. » ;
– « this software is based in part on the work of the Independent JPEG Group ».

    <span id="5.4"><a href="#Table des matières">5.4. Annexes et présent document</a></span>
    --------------------------------

Le dossier « docs » contient les éléments suivants :
– fichiers de licences :
  – pour le code source et les scripts et les ressources,
  – nommés « LICENSE_X.txt » avec « X » comme identifiant de licence ;
– fichiers d’attributions :
  – pour les éléments inclus dans le fichier exécutable,
  – nommés « NOTICE_X.txt » avec « X » comme nom d’élément ;
– archive du code source de pygame-ce 2.5.8 :
  – nommée « SOURCE_CODE_pygame-ce.tar.gz » ;
– fichiers d’image :
  – représentant l’intérieur de la fenêtre à différents instants,
  – reproduisant des ressources conservant leurs conditions de licence,
  – affichant des textes sous licence GPL-3.0-or-later,
  – sous licence GPL-3.0-or-later pour l’arrangement des ressources.

Le présent document :
– se trouve à l’adresse
  <a href="https://github.com/pierre-halipre/balade-dans-la-clairiere/releases/download/v1/lisezmoi.txt">&lt;https://github.com/pierre-halipre/balade-dans-la-clairiere/releases/</a>
  <a href="https://github.com/pierre-halipre/balade-dans-la-clairiere/releases/download/v1/lisezmoi.txt">download/v1/lisezmoi.txt&gt;</a> ;
– est distribué sous licence GPL-3.0-or-later.

  <span id="6"><a href="#Table des matières">6. Informations utiles</a></span>
  ======================

Contactez l’auteur :
– à l’adresse <a href="mailto:pierre.halipre@mailo.com">&lt;pierre.halipre@mailo.com&gt;</a> ;
– pour toute question ;
– pour signaler une anomalie.

Retrouvez « Balade dans la clairière » :
– à l’adresse <a href="https://github.com/pierre-halipre/balade-dans-la-clairiere">&lt;https://github.com/pierre-halipre/balade-dans-la-clairiere&gt;</a> ;
– pour suivre ses actualités.

===============================================================================
                    « Copyright 2023, 2026 Pierre Halipré »
===============================================================================

</pre>
