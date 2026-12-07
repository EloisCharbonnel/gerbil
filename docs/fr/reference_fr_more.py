"""Explications en français (suite) : interface, planches, outils, installateur, tests.
Même clé que reference_fr.py : "fichier:Classe.fonction"."""

FR = {
    # ======================================================================== gerbil_gui.pyw
    "gerbil_gui.pyw:__module__": "L'interface graphique de Gerbil. On choisit les photos (dossiers ou fichiers) et "
        "les options, puis « Run » : le moteur tourne en arrière-plan et chaque photo traitée s'affiche dans le "
        "journal. Les paquets Python manquants (numpy, OpenCV, Pillow, rawpy) sont détectés et peuvent être "
        "installés depuis la fenêtre ; en console : py -3 gerbil_gui.pyw --install (ou --check).",
    "gerbil_gui.pyw:open_photo_image": "La photo redressée, telle que le moteur la voit (un RAW est développé de la "
        "même façon ; « small » : demi-taille, pour les aperçus). Renvoie une image PIL en RVB.",
    "gerbil_gui.pyw:python_exe": "Le Python « console » de l'installation (l'interface peut tourner sous pythonw, "
        "sans console).",
    "gerbil_gui.pyw:missing_packages": "Les paquets Python encore à installer (aucun dans la version .exe, qui "
        "contient tout).",
    "gerbil_gui.pyw:has_ai": "Vrai quand onnxruntime (le moteur de l'IA) est disponible.",
    "gerbil_gui.pyw:pip_command": "La commande pip qui installe des paquets pour le Python trouvé.",
    "gerbil_gui.pyw:imports_ok": "Vérifie les imports dans un nouveau processus : un paquet tout juste installé y "
        "est visible.",
    "gerbil_gui.pyw:console_install": "Install.bat : installe ce qui manque, dans le Python qui exécute ce fichier.",
    "gerbil_gui.pyw:count_photos": "Le nombre de photos (extensions connues) d'un dossier.",
    "gerbil_gui.pyw:load_settings": "Les réglages de l'interface (~/.gerbil.json, ou les fichiers des anciens noms), "
        "complétés par les valeurs par défaut.",
    "gerbil_gui.pyw:Tooltip": "La bulle d'aide qui apparaît quand la souris reste sur un élément. Elle disparaît "
        "quand la souris s'en va (vérifié toutes les 250 ms, car une liste déroulante ou une fenêtre ouverte "
        "entre-temps peut « avaler » l'événement de sortie), à un clic, et au bout de 8 s ; une seule bulle à "
        "la fois.",
    "gerbil_gui.pyw:Tooltip.__init__": "Attache la bulle à l'élément : montrée quand la souris s'y arrête, cachée à "
        "la sortie, au clic, à la perte du focus ou à la destruction.",
    "gerbil_gui.pyw:Tooltip._schedule": "La souris entre : la bulle sera montrée dans 450 ms.",
    "gerbil_gui.pyw:Tooltip._pointer_inside": "Vrai quand le pointeur est sur l'élément (ou l'un de ses enfants).",
    "gerbil_gui.pyw:Tooltip._show": "Montre la bulle sous l'élément, si la souris y est encore ; une seule bulle à "
        "la fois.",
    "gerbil_gui.pyw:Tooltip._watch": "Toutes les 250 ms : cache la bulle si la souris est partie, ou après 8 s.",
    "gerbil_gui.pyw:Tooltip._hide": "Cache la bulle et annule ce qui était prévu.",
    "gerbil_gui.pyw:ScaleWindow": "L'échelle à la main pour une photo : deux points de distance connue, cliqués sur "
        "la photo (redressée comme le moteur la voit). Enregistrée dans gerbil_scales.json à côté de la photo ; "
        "le moteur l'utilise alors au lieu de chercher l'échelle.",
    "gerbil_gui.pyw:ScaleWindow.__init__": "Construit la fenêtre. seq : série de photos corrigées l'une après l'autre "
        "(voir App.scale_series) ; on_saved : appelé après l'enregistrement (fenêtre de vérification) ; learn : "
        "reçoit les deux points au lieu d'enregistrer une échelle manuelle (profil de site : apprendre une "
        "échelle).",
    "gerbil_gui.pyw:ScaleWindow.fit": "La photo entière dans la fenêtre.",
    "gerbil_gui.pyw:ScaleWindow.to_screen": "Pixel de la photo → position dans la fenêtre (zoom et décalage de la vue).",
    "gerbil_gui.pyw:ScaleWindow.to_image": "Position dans la fenêtre → pixel de la photo.",
    "gerbil_gui.pyw:ScaleWindow.redraw": "Dessine la partie visible de la photo, les deux points, le segment et la "
        "bande de l'échelle.",
    "gerbil_gui.pyw:ScaleWindow.values": "(px/cm, largeur en cm) d'après les deux points et les champs ; px/cm vide "
        "quand il ne peut pas être calculé.",
    "gerbil_gui.pyw:ScaleWindow.update_readout": "Le texte sous les champs : distance en pixels, px/cm et ppp (ppi).",
    "gerbil_gui.pyw:ScaleWindow.press": "Clic : attrape un point proche, ou place un nouveau point.",
    "gerbil_gui.pyw:ScaleWindow.move": "Glisser : déplace le point attrapé.",
    "gerbil_gui.pyw:ScaleWindow.pan_move": "Bouton droit maintenu : déplace la vue.",
    "gerbil_gui.pyw:ScaleWindow.wheel": "Molette : zoom sur le point sous la souris.",
    "gerbil_gui.pyw:ScaleWindow._load": "Les échelles manuelles du dossier (gerbil_scales.json).",
    "gerbil_gui.pyw:ScaleWindow._write": "Écrit les échelles manuelles (à côté, puis échangé) ; le fichier de l'ancien "
        "nom est supprimé.",
    "gerbil_gui.pyw:ScaleWindow.save": "Enregistre l'échelle de la photo (ou la donne au profil en mode "
        "apprentissage), puis photo suivante de la série, ou propose de retraiter la photo.",
    "gerbil_gui.pyw:ScaleWindow.skip": "Série : laisse cette photo sans échelle et passe à la suivante.",
    "gerbil_gui.pyw:ScaleWindow.close": "Fermer (une photo) ou Arrêter (série : les photos déjà réglées peuvent alors "
        "être traitées).",
    "gerbil_gui.pyw:ScaleWindow.remove": "Supprime l'échelle manuelle de la photo (la détection est de nouveau "
        "utilisée).",
    "gerbil_gui.pyw:load_project_file": "Le projet d'un dossier (dictionnaire), un nouveau s'il n'y en a pas ; None si "
        "le fichier est illisible.",
    "gerbil_gui.pyw:save_project_file": "Écrit gerbil_project.json (écrit à côté puis échangé : jamais à moitié "
        "écrit).",
    "gerbil_gui.pyw:project_values": "Les valeurs d'une photo : celles communes, remplacées par les siennes.",
    "gerbil_gui.pyw:first_item": "De plusieurs valeurs séparées par « ; » (B27 ; B20 ; R3), celle au plus petit "
        "numéro parmi celles du même genre que la première (B20) - comme gerbil.py : first_item.",
    "gerbil_gui.pyw:field_problems": "Ce qui ne va pas dans la valeur d'un champ, d'après son « check » (comme "
        "gerbil.py : value_problems).",
    "gerbil_gui.pyw:App.import_profile": "Un fichier de profil (reçu d'une équipe : réglages, champs, mots-clés, modèle "
        "de nom) copié dans la bibliothèque et choisi.",
    "gerbil_gui.pyw:App.profile_data": "Le profil choisi (dict), ou None.",
    "gerbil_gui.pyw:ProjectWindow.keyword_field": "Le champ qui reçoit des mots-clés cochés dans un arbre (profil), ou "
        "None.",
    "gerbil_gui.pyw:ProjectWindow.problems": "Ce qui ne va pas dans les valeurs d'une photo (champs obligatoires vides, "
        "valeurs mal écrites).",
    "gerbil_gui.pyw:ProjectWindow.keywords": "Les listes de mots-clés du profil en arbre à cocher, pour les photos "
        "sélectionnées (ou données).",
    "gerbil_gui.pyw:project_output_name": "Le nom de sortie d'une photo (comme project_name du moteur), ou son propre "
        "nom s'il n'y a pas de modèle.",
    "gerbil_gui.pyw:rule_regex": "La règle de nommage telle que -match de PowerShell la lit : expression régulière "
        ".NET, sans distinction de casse, trouvée n'importe où dans le nom sauf ancrée par ^ et $. Les groupes "
        "nommés .NET (?<nom>…) sont acceptés, et (?-i) au début rend la règle sensible à la casse.",
    "gerbil_gui.pyw:ps_escape": "Un texte pris littéralement dans une expression régulière .NET / PowerShell (comme "
        "[regex]::Escape).",
    "gerbil_gui.pyw:build_rule": "Construit une règle PowerShell faite de « regards en avant » (chacun teste le nom "
        "entier), par exemple (?-i)^(?!.*[a-z])(?=QSR25)(?=.{1,40}$) ; sensible à la casse quand un morceau "
        "l'exige.",
    "gerbil_gui.pyw:read_table": "Les lignes (listes de textes) d'un CSV ou de la première feuille d'un fichier Excel "
        ".xlsx.",
    "gerbil_gui.pyw:FieldDialog": "Ajoute ou modifie un champ du projet : libellé, clé (nom utilisé dans le modèle), "
        "obligatoire, choix possibles.",
    "gerbil_gui.pyw:FieldDialog.__init__": "La petite fenêtre de création ou de modification d'un champ.",
    "gerbil_gui.pyw:FieldDialog.ok": "Vérifie et renvoie le champ (clé faite de lettres, chiffres et _).",
    "gerbil_gui.pyw:ProjectWindow": "Le projet d'un dossier de photos (gerbil_project.json à côté d'elles) : champs, "
        "modèle de nom, règle de nommage, valeurs communes, et un tableau d'une ligne par photo (double-clic pour "
        "modifier une case ; plusieurs lignes sélectionnées : « Set for selected », « Number the selected ») ; "
        "import d'un inventaire CSV / Excel. Les fichiers produits prennent les noms construits avec le modèle "
        "(les photos gardent les leurs).",
    "gerbil_gui.pyw:ProjectWindow.__init__": "La fenêtre du renommage en lot : champs, modèle, règle et son assistant, "
        "valeurs communes, tableau des photos avec aperçu, boutons ; une barre à tirer entre le haut et le tableau.",
    "gerbil_gui.pyw:ProjectWindow.fields": "Les champs du projet.",
    "gerbil_gui.pyw:ProjectWindow.rebuild": "Les champs ont changé : jetons, valeurs communes et colonnes du tableau "
        "redessinés.",
    "gerbil_gui.pyw:ProjectWindow.fill": "Remplit le tableau : une ligne par photo, ses valeurs et son nom de sortie.",
    "gerbil_gui.pyw:ProjectWindow.update_preview": "Exemple de nom de sortie, et avertissement quand un nom est utilisé "
        "deux fois.",
    "gerbil_gui.pyw:ProjectWindow.changes": "Le modèle a changé : noms de sortie recalculés.",
    "gerbil_gui.pyw:ProjectWindow.set_common": "Donne une valeur commune à toutes les photos.",
    "gerbil_gui.pyw:ProjectWindow.headings": "Les titres des colonnes ; une valeur commune est écrite dans le titre "
        "(les cases contiennent les valeurs propres à chaque photo, qui la remplacent).",
    "gerbil_gui.pyw:ProjectWindow.set_value": "Donne la valeur d'un champ pour une photo (tableau et projet).",
    "gerbil_gui.pyw:ProjectWindow.ext_changed": "« Extension in lowercase » coché ou non.",
    "gerbil_gui.pyw:ProjectWindow.case_changed": "La casse de l'extension des fichiers écrits a été choisie.",
    "gerbil_gui.pyw:ProjectWindow.ext_feedback": "Le nombre de photos dont l'extension a des majuscules.",
    "gerbil_gui.pyw:ProjectWindow.helper_changed": "Morceaux cochés → règle écrite dans le champ de la règle (qui reste "
        "modifiable à la main).",
    "gerbil_gui.pyw:ProjectWindow.rule_feedback": "La règle en ligne PowerShell, et le résultat pour le nom à tester "
        "(ou le premier nom de sortie).",
    "gerbil_gui.pyw:ProjectWindow.show_thumb": "Petite vue de la photo de la ligne sélectionnée (la première).",
    "gerbil_gui.pyw:ProjectWindow.render_thumb": "L'aperçu ajusté à la place disponible (il suit la barre entre "
        "tableau et aperçu).",
    "gerbil_gui.pyw:ProjectWindow.after_resize": "Aperçu redessiné un instant après le redimensionnement de la "
        "fenêtre.",
    "gerbil_gui.pyw:ProjectWindow.open_photo": "Ouvre la photo sélectionnée dans la visionneuse de Windows.",
    "gerbil_gui.pyw:ProjectWindow.select_all": "Sélectionne toutes les lignes (Ctrl+A).",
    "gerbil_gui.pyw:ProjectWindow.cell_clicked": "Clic dans le tableau : la case devient la case active (poignée de "
        "recopie).",
    "gerbil_gui.pyw:ProjectWindow.place_handle": "Le petit carré au coin inférieur droit de la case active (poignée de "
        "recopie, comme dans Excel).",
    "gerbil_gui.pyw:ProjectWindow.fill_start": "La poignée de recopie est saisie (Ctrl : numérotation).",
    "gerbil_gui.pyw:ProjectWindow.fill_move": "Glisser la poignée : lignes couvertes, tableau défilant à ses bords.",
    "gerbil_gui.pyw:ProjectWindow.fill_end": "Poignée relâchée : la valeur est recopiée (ou numérotée) dans les lignes "
        "couvertes.",
    "gerbil_gui.pyw:ProjectWindow.fill_down": "Ctrl+D : les valeurs de la première ligne sélectionnée recopiées dans "
        "les autres (seulement la colonne active si une case est active, sinon tous les champs).",
    "gerbil_gui.pyw:ProjectWindow.edit_cell": "Double-clic : modifie la case sur place (champ de saisie ou liste de "
        "choix).",
    "gerbil_gui.pyw:ProjectWindow._ask_field": "Petite boîte de dialogue : un champ et une valeur (ou un nombre de "
        "départ et un pas).",
    "gerbil_gui.pyw:ProjectWindow.set_selected": "Même valeur pour les photos sélectionnées.",
    "gerbil_gui.pyw:ProjectWindow.number_selected": "Numérote les photos sélectionnées (départ, pas, zéros).",
    "gerbil_gui.pyw:ProjectWindow.add_field": "Ajoute un champ.",
    "gerbil_gui.pyw:ProjectWindow._pick_field": "Demande sur quel champ agir.",
    "gerbil_gui.pyw:ProjectWindow.edit_field": "Modifie un champ (ses valeurs suivent un changement de clé).",
    "gerbil_gui.pyw:ProjectWindow.remove_field": "Supprime un champ et ses valeurs.",
    "gerbil_gui.pyw:ProjectWindow.import_table": "Importe les valeurs d'un inventaire CSV ou Excel : lignes associées "
        "aux photos par leur nom, colonnes associées aux champs.",
    "gerbil_gui.pyw:ProjectWindow.save": "Vérifie la règle et enregistre gerbil_project.json (puis lance le "
        "traitement, si demandé).",
    "gerbil_gui.pyw:ProjectWindow.close": "Ferme, en proposant d'enregistrer les changements.",
    "gerbil_gui.pyw:ReviewWindow": "La vérification et la correction des détourages, photo par photo (les douteuses "
        "d'abord) : la photo avec le contour du détourage (vert) et de l'échelle (magenta) ; pinceaux effacer / "
        "ajouter, suppression d'un morceau entier d'un clic, annulation ; orientation de l'objet (un trait le "
        "long du bord, ou des quarts de tour) ; accès à l'échelle manuelle. Les corrections sont enregistrées à "
        "côté des photos (gerbil_edits) pour qu'un traitement suivant les garde ; les photos corrigées sont "
        "ensuite retraitées.",
    "gerbil_gui.pyw:ReviewWindow.__init__": "La fenêtre de vérification : liste des photos, vue, outils, orientation, "
        "informations, boutons ; raccourcis clavier et souris.",
    "gerbil_gui.pyw:ReviewWindow.goto": "Affiche la photo n° i : son détourage (ou les corrections déjà "
        "enregistrées), son angle, ses informations ; remet l'historique d'annulation à zéro.",
    "gerbil_gui.pyw:ReviewWindow.show_info": "Les champs du projet de la photo, avec ses propres valeurs (les valeurs "
        "communes sont données en indication).",
    "gerbil_gui.pyw:ReviewWindow.save_info": "Enregistre dans son projet les informations saisies pour la photo "
        "affichée ; vrai si quelque chose a changé.",
    "gerbil_gui.pyw:ReviewWindow.fit": "La photo entière dans la vue. Refait une fois que la fenêtre a sa vraie "
        "taille (à l'ouverture la zone de dessin fait encore 1 × 1 pixel : la première photo resterait "
        "invisible).",
    "gerbil_gui.pyw:ReviewWindow.to_screen": "Pixel de la photo → position dans la fenêtre.",
    "gerbil_gui.pyw:ReviewWindow.to_image": "Position dans la fenêtre → pixel de la photo.",
    "gerbil_gui.pyw:ReviewWindow.view_base": "La photo telle qu'affichée pour la vue actuelle (gardée en mémoire : "
        "refaite seulement quand la vue change).",
    "gerbil_gui.pyw:ReviewWindow.redraw": "Photo (en mémoire) + détourage (fond assombri, contour vert) + contour de "
        "l'échelle + trait ou lasso en cours.",
    "gerbil_gui.pyw:ReviewWindow.schedule_redraw": "Au plus un rafraîchissement toutes les 30 ms pendant qu'on peint "
        "(le masque lui-même est modifié tout de suite).",
    "gerbil_gui.pyw:ReviewWindow.wheel": "Molette : zoom sur le point sous la souris.",
    "gerbil_gui.pyw:ReviewWindow.pan_move": "Déplace la vue tant qu'un bouton est maintenu.",
    "gerbil_gui.pyw:ReviewWindow.view_span": "La partie visible de la photo sur un axe : (début, longueur) en pixels "
        "de la photo.",
    "gerbil_gui.pyw:ReviewWindow.scroll_view": "Les commandes des barres de défilement : « moveto f » ou « scroll n "
        "units|pages ».",
    "gerbil_gui.pyw:ReviewWindow.nudge": "Flèches du clavier : déplacent la vue.",
    "gerbil_gui.pyw:ReviewWindow.update_bars": "Barres de défilement ajustées à la partie visible de la photo.",
    "gerbil_gui.pyw:ReviewWindow.hover": "Le cercle du pinceau sous la souris.",
    "gerbil_gui.pyw:ReviewWindow.tool_changed": "Un outil est choisi : le modèle « un clic » est préparé quand c'est "
        "lui.",
    "gerbil_gui.pyw:ReviewWindow.prepare_click": "Charge le modèle (téléchargé une fois, 45 Mo) et encode la photo "
        "affichée, en arrière-plan.",
    "gerbil_gui.pyw:ReviewWindow.click_prepared": "La photo est prête pour le « un clic » (ou l'erreur est affichée).",
    "gerbil_gui.pyw:ReviewWindow.show_click_hint": "Comment utiliser l'outil « un clic ».",
    "gerbil_gui.pyw:ReviewWindow.click_object": "Un clic : l'objet sous le clic (Segment Anything, avec le bord du "
        "détourage calculé là où ils sont d'accord) est ajouté (ou retiré avec Maj).",
    "gerbil_gui.pyw:ReviewWindow._save_patch": "Garde la partie du masque qui va changer, pour l'annulation (30 "
        "étapes).",
    "gerbil_gui.pyw:ReviewWindow.typing": "Un champ de texte du panneau a le clavier : l'espace et les flèches sont "
        "pour lui.",
    "gerbil_gui.pyw:ReviewWindow.press": "Bouton de la souris enfoncé : commence le pinceau, le lasso, le trait, ou "
        "agit tout de suite (morceau, un clic) ; espace maintenue : déplace la vue.",
    "gerbil_gui.pyw:ReviewWindow.drag": "Souris déplacée bouton enfoncé : peint, prolonge le lasso ou le trait.",
    "gerbil_gui.pyw:ReviewWindow._paint": "Peint (ou efface) un coup de pinceau dans le masque.",
    "gerbil_gui.pyw:ReviewWindow.release": "Bouton relâché : termine le coup de pinceau, remplit le lasso, ou tourne "
        "l'objet selon le trait tracé.",
    "gerbil_gui.pyw:ReviewWindow.rim_angle": "La rotation (en degrés, sens inverse des aiguilles d'une montre) qui rend "
        "le trait horizontal avec l'objet en dessous.",
    "gerbil_gui.pyw:ReviewWindow.turn": "Quart de tour de l'objet (ou retour à 0).",
    "gerbil_gui.pyw:ReviewWindow.undo": "Annule la dernière modification du masque ou de l'angle.",
    "gerbil_gui.pyw:ReviewWindow.reset": "Annule toutes les modifications non enregistrées de cette photo ; si des "
        "corrections avaient été enregistrées, propose de les supprimer aussi (le détourage calculé revient au "
        "prochain traitement).",
    "gerbil_gui.pyw:ReviewWindow.remove_saved": "Supprime les corrections enregistrées pour une photo.",
    "gerbil_gui.pyw:ReviewWindow.update_thumb": "L'objet tel qu'il sera exporté (tourné), en petit.",
    "gerbil_gui.pyw:ReviewWindow.list_text": "Le texte d'une photo dans la liste : marque d'état, nom, état de "
        "l'export.",
    "gerbil_gui.pyw:ReviewWindow.mark": "Change l'état d'export affiché pour une photo.",
    "gerbil_gui.pyw:ReviewWindow.saved_mask_file": "Le chemin du masque corrigé d'une photo (gerbil_edits).",
    "gerbil_gui.pyw:ReviewWindow.saved_entry": "Les corrections enregistrées pour une photo (masque corrigé ? angle).",
    "gerbil_gui.pyw:ReviewWindow.export": "La photo est retraitée en arrière-plan dès que ses corrections sont "
        "enregistrées : résultats et aperçus sont à jour sans repasser par toutes les photos.",
    "gerbil_gui.pyw:ReviewWindow.pump": "Lance les exports en attente dès que la fenêtre principale est libre (un "
        "traitement à la fois, toutes les photos en attente ensemble).",
    "gerbil_gui.pyw:ReviewWindow.save_current": "Enregistre les corrections de la photo affichée (gerbil_edits à côté "
        "de la photo) ; vrai si quelque chose a changé.",
    "gerbil_gui.pyw:ReviewWindow.accept": "Enregistre les corrections de la photo, la réexporte, affiche la suivante.",
    "gerbil_gui.pyw:ReviewWindow.fix_scale": "Ouvre l'échelle manuelle de la photo.",
    "gerbil_gui.pyw:ReviewWindow.close": "Ferme, en proposant de garder les corrections de la photo affichée.",
    "gerbil_gui.pyw:PlatesWindow": "Les planches d'un dossier de résultats (gerbil_plates) : objets à une échelle "
        "choisie sur des pages, légendes, barre d'échelle graphique à la manière de QGIS ; aperçu en direct des "
        "pages ; écrites en SVG (Illustrator, Inkscape). Les réglages sont gardés (style maison de la barre "
        "d'échelle).",
    "gerbil_gui.pyw:PlatesWindow.__init__": "La fenêtre des planches : trois onglets de réglages (planche, barre "
        "d'échelle, échelles et dessins), aperçu en direct avec zoom, boutons.",
    "gerbil_gui.pyw:PlatesWindow.object_scales": "Petite fenêtre : chaque objet avec sa taille et son échelle (celle "
        "de la planche, ou une choisie pour lui).",
    "gerbil_gui.pyw:PlatesWindow.count_text": "Combien d'objets (ou de photos) ont une taille réelle, et combien "
        "sont laissés de côté.",
    "gerbil_gui.pyw:PlatesWindow.reload_images": "Planches libres : une échelle a été donnée ou retirée ; les photos "
        "sont relues et l'aperçu redessiné.",
    "gerbil_gui.pyw:PlatesWindow.measure": "Planches libres : la fenêtre d'échelle pour une photo du dossier (deux "
        "clics sur une longueur connue).",
    "gerbil_gui.pyw:PlatesWindow.photo_scales": "Planches libres : les photos du dossier avec leur taille réelle, ou "
        "« sans échelle » ; un double-clic (ou le bouton) mesure l'échelle de l'une d'elles sur la photo.",
    "gerbil_gui.pyw:PlatesWindow.wheel": "Zoom sur le point sous la souris (1 = page entière, jusqu'à 8).",
    "gerbil_gui.pyw:PlatesWindow.object_menu": "Clic droit sur un objet de l'aperçu : un menu d'échelles pour lui "
        "(gardé dans les réglages de la planche).",
    "gerbil_gui.pyw:PlatesWindow.pick_drawings": "Choisit le dossier des dessins.",
    "gerbil_gui.pyw:PlatesWindow.colour_button": "Une pastille de couleur qui ouvre le sélecteur de couleur.",
    "gerbil_gui.pyw:PlatesWindow.settings": "Les PlateSettings lus dans la fenêtre (un nombre invalide garde sa valeur "
        "précédente).",
    "gerbil_gui.pyw:PlatesWindow.changed": "Un réglage a changé : l'aperçu est redessiné un instant plus tard.",
    "gerbil_gui.pyw:PlatesWindow.thumb": "L'image réduite d'un objet pour l'aperçu (gardée en mémoire).",
    "gerbil_gui.pyw:PlatesWindow.refresh": "Met en page les planches avec les réglages actuels et dessine la page "
        "affichée.",
    "gerbil_gui.pyw:PlatesWindow.turn": "Planche précédente / suivante.",
    "gerbil_gui.pyw:PlatesWindow.write": "Écrit les planches SVG dans un fil d'exécution séparé.",
    "gerbil_gui.pyw:PlatesWindow.written": "Planches écrites : message, réglages enregistrés.",
    "gerbil_gui.pyw:PlatesWindow.open_folder": "Ouvre le dossier des planches.",
    "gerbil_gui.pyw:PlatesWindow.close": "Ferme, en enregistrant les réglages (style maison).",
    "gerbil_gui.pyw:profile_names": "Les noms des profils de site de la bibliothèque.",
    "gerbil_gui.pyw:profile_path": "Le fichier d'un profil de la bibliothèque.",
    "gerbil_gui.pyw:safe_name": "Un nom utilisable comme nom de fichier Windows.",
    "gerbil_gui.pyw:ProfileWindow": "Le profil de site : ce que l'on sait des photos d'un site ou d'une campagne (fond, "
        "échelles apprises, options), choisi une fois dans la fenêtre principale au lieu de tout régler de "
        "nouveau. Enregistré dans la bibliothèque des profils ; « Put next to the photos… » le copie en "
        "gerbil_profile.json dans un dossier de photos, où le moteur l'utilise tout seul (et l'équipe peut le "
        "partager).",
    "gerbil_gui.pyw:ProfileWindow.__init__": "La fenêtre du profil : nom, fond, échelles apprises, options.",
    "gerbil_gui.pyw:ProfileWindow.fill": "La liste des échelles apprises et le résumé des options gardées.",
    "gerbil_gui.pyw:ProfileWindow.learn": "Choisir une photo montrant l'échelle et ouvrir la fenêtre de l'échelle en "
        "mode apprentissage.",
    "gerbil_gui.pyw:ProfileWindow.learned": "Apprend l'échelle à partir des deux points donnés (learn_scale du "
        "moteur).",
    "gerbil_gui.pyw:ProfileWindow.remove_scale": "Supprime une échelle apprise.",
    "gerbil_gui.pyw:ProfileWindow.take_options": "Garde dans le profil les options de la fenêtre principale.",
    "gerbil_gui.pyw:ProfileWindow.data": "Le profil tel qu'il est enregistré.",
    "gerbil_gui.pyw:ProfileWindow.save": "Enregistre le profil dans la bibliothèque et le choisit.",
    "gerbil_gui.pyw:ProfileWindow.export": "Écrit le profil en gerbil_profile.json dans un dossier de photos.",
    "gerbil_gui.pyw:IptcWindow": "Les champs IPTC du renommage en lot : pour chaque champ IPTC Core, un texte où "
        "{champ} est remplacé par la valeur de la photo et {name} par le nom de sortie (un texte sans accolades "
        "est le même pour toutes, par exemple le copyright). Inscrits dans le PSD / TIFF, la copie de l'original "
        "et, si coché, un fichier .xmp à côté de chaque photo originale.",
    "gerbil_gui.pyw:IptcWindow.__init__": "La fenêtre IPTC : un texte par champ IPTC, option du .xmp, exemple.",
    "gerbil_gui.pyw:IptcWindow.mapping": "Les champs IPTC remplis.",
    "gerbil_gui.pyw:IptcWindow.preview": "Exemple des valeurs IPTC de la photo sélectionnée.",
    "gerbil_gui.pyw:IptcWindow.default": "Le modèle par défaut.",
    "gerbil_gui.pyw:IptcWindow.ok": "Garde les réglages IPTC dans le projet.",
    "gerbil_gui.pyw:InventoryWindow": "L'inventaire de dossiers de documentation en CSV (inventory de gerbil_tools), "
        "avec la ligne PowerShell qui fait la même chose, affichée pour apprendre.",
    "gerbil_gui.pyw:InventoryWindow.__init__": "La fenêtre de l'inventaire : dossiers, types de fichiers, champs des "
        "noms, ligne PowerShell.",
    "gerbil_gui.pyw:InventoryWindow.add": "Ajoute un dossier.",
    "gerbil_gui.pyw:InventoryWindow.chosen": "Les dossiers et types de fichiers choisis.",
    "gerbil_gui.pyw:InventoryWindow.out_path": "Le chemin par défaut du CSV.",
    "gerbil_gui.pyw:InventoryWindow.update_line": "Met à jour la ligne PowerShell.",
    "gerbil_gui.pyw:InventoryWindow.write": "Écrit l'inventaire et l'ouvre.",
    "gerbil_gui.pyw:ThumbnailsWindow": "Les vignettes en lot (thumbnails de gerbil_tools), pour les bases de données.",
    "gerbil_gui.pyw:ThumbnailsWindow.__init__": "La fenêtre des vignettes : dossier, taille, format.",
    "gerbil_gui.pyw:ThumbnailsWindow.browse": "Choisit le dossier.",
    "gerbil_gui.pyw:ThumbnailsWindow.run": "Fabrique les vignettes dans un fil d'exécution séparé.",
    "gerbil_gui.pyw:ThumbnailsWindow.done": "Vignettes faites : message, dossier ouvert.",
    "gerbil_gui.pyw:App": "La fenêtre principale : une colonne de cinq étapes (photographies sources, nommage et métadonnées, traitement, vérification, publication) et la page de l'étape choisie ; elle lance le moteur et ouvre les autres fenêtres.",
    "gerbil_gui.pyw:App.__init__": "La fenêtre principale : réglages, langue, polices, styles, éléments, vérification des paquets ; taille selon l'écran.",
    "gerbil_gui.pyw:App._icon": "La gerbille à l'appareil photo : icône de la fenêtre et image de la colonne des étapes.",
    "gerbil_gui.pyw:App._style": 'Couleurs et polices des éléments (styles ttk), communes à toutes les fenêtres.',
    "gerbil_gui.pyw:App._build": "La colonne des étapes à gauche, la page de l'étape sur le papier carroyé.",
    "gerbil_gui.pyw:App._photos_card": "La carte des photos : boutons, liste, dossier de résultats, profil de site.",
    "gerbil_gui.pyw:App.apply_profile": "Les options gardées dans le profil choisi sont reportées dans la fenêtre.",
    "gerbil_gui.pyw:App.profiles_changed": "Liste des profils mise à jour, le profil enregistré choisi.",
    "gerbil_gui.pyw:App._options_card": "La carte des options (fichiers, traitement, échelle et mise en page, "
        "nettoyage, IA).",
    "gerbil_gui.pyw:App._ai_ticked": "IA cochée : propose d'installer onnxruntime s'il manque.",
    "gerbil_gui.pyw:App.check_packages": "Bandeau et bouton Run selon les paquets nécessaires.",
    "gerbil_gui.pyw:App.install_required": "Installe les paquets manquants (pip, en arrière-plan).",
    "gerbil_gui.pyw:App._sync": "Active les options qui dépendent d'une autre.",
    "gerbil_gui.pyw:App.add_paths": "Ajoute des dossiers / photos à la liste (avec leur nombre de photos).",
    "gerbil_gui.pyw:App.add_folder": "Ajoute un dossier de photos.",
    "gerbil_gui.pyw:App.add_typed_path": "Ajoute le dossier ou la photo dont le chemin a été tapé ou collé à "
        "l'étape 01 (guillemets de « Copier en tant que chemin » acceptés ; plusieurs chemins séparés par « ; »).",
    "gerbil_gui.pyw:App.naming_saved": "Renommage en lot d'un dossier enregistré : les photos déjà traitées suivent "
        "sans être retraitées (alertes des noms, « _to_be_verified », casse des extensions) ; les tableaux des "
        "étapes 03 et 04 sont redessinés. Les photos dont le nom ou les informations ont changé doivent être "
        "retraitées : elles sont renvoyées quand l'utilisateur l'accepte.",
    "gerbil_gui.pyw:App.add_files": "Ajoute des photos.",
    "gerbil_gui.pyw:App.project": "Le projet du dossier sélectionné dans la liste (ou du dossier de la photo "
        "sélectionnée).",
    "gerbil_gui.pyw:App.set_scale": "L'échelle manuelle d'une photo : celle sélectionnée dans la liste, sinon une à "
        "choisir.",
    "gerbil_gui.pyw:App.scale_series": "Les échelles manuelles de plusieurs photos, une fenêtre après l'autre ; les "
        "photos dont l'échelle a été enregistrée peuvent ensuite être retraitées en une fois.",
    "gerbil_gui.pyw:App.next_scale": "Série d'échelles manuelles : ouvre la photo suivante.",
    "gerbil_gui.pyw:App.remove": "Retire les lignes sélectionnées de la liste.",
    "gerbil_gui.pyw:App.clear": "Vide la liste.",
    "gerbil_gui.pyw:App.pick_output": "Choisit le dossier de résultats (pas un dossier de photos).",
    "gerbil_gui.pyw:App._collect": "Lit les options ; renvoie les arguments de la ligne de commande (seulement ce qui "
        "diffère des valeurs par défaut).",
    "gerbil_gui.pyw:App.save_settings": "Enregistre les réglages de l'interface.",
    "gerbil_gui.pyw:App.run": "Traite les photos de la liste (ou celles données : une photo dont l'échelle vient "
        "d'être réglée, des photos corrigées dans la vérification). quiet : pas de question à la fin (exports de "
        "la vérification).",
    "gerbil_gui.pyw:App._start": "Lance le moteur (« script ») ou pip (« pip » : paquets nécessaires, « pip-ai » : "
        "onnxruntime).",
    "gerbil_gui.pyw:App._stop_bar": "Arrête la barre de progression animée.",
    "gerbil_gui.pyw:App._reader": "Fil d'exécution qui lit la sortie du moteur ligne par ligne (dans une file "
        "d'attente).",
    "gerbil_gui.pyw:App._poll": "Toutes les 100 ms : traite les lignes reçues ; détecte la fin du processus.",
    "gerbil_gui.pyw:App._handle": 'Une ligne du moteur : progression, tableau des résultats, détails techniques, dossier des résultats.',
    "gerbil_gui.pyw:App._summary": '« 12 ok, 3 à vérifier, 1 échec ».',
    "gerbil_gui.pyw:App._finished": "Fin d'un traitement : état, propositions (échelles manuelles), fichier "
        "d'autotest.",
    "gerbil_gui.pyw:App.cancel": "Arrête le traitement (tout l'arbre de processus).",
    "gerbil_gui.pyw:App.review": "La fenêtre de vérification sur les dossiers de résultats du dernier traitement (ou "
        "un dossier de résultats à choisir).",
    "gerbil_gui.pyw:App.free_plates": "La fenêtre des planches libres sur un dossier de photos (photos de "
        "terrain, orthophotos) choisi par l'utilisateur.",
    "gerbil_gui.pyw:App.plates": "La fenêtre des planches sur un dossier de résultats (le dernier traité, ou un à "
        "choisir).",
    "gerbil_gui.pyw:App.open_results": "Ouvre les dossiers de résultats.",
    "gerbil_gui.pyw:App.help": "Ouvre le guide dans la langue de l'interface (sinon le README).",
    "gerbil_gui.pyw:App.close": "Ferme (en arrêtant d'abord un traitement, si on le veut) et enregistre les réglages.",
    "gerbil_gui.pyw:App._log": 'Ajoute un texte aux détails techniques, dans une couleur.',
    "gerbil_gui.pyw:App._clear_log": 'Vide les détails techniques.',
    "gerbil_gui.pyw:main": "Point d'entrée de l'interface : --install / --check pour Install.bat, --selftest, ou la "
        "fenêtre.",

    # ======================================================================== gerbil_plates.py
    "gerbil_plates.py:__module__": "Les planches : les objets détourés d'un dossier de résultats mis en page à une "
        "échelle choisie (1:1, 1:2, 1:3…), écrits en fichiers SVG qui s'ouvrent dans Illustrator ou Inkscape. "
        "Chaque objet garde sa vraie taille à l'échelle de la planche (lue dans la résolution de son "
        "_outlined.tif, qui est à 1:1). Les objets sont placés en rangées, dans l'ordre choisi, avec une légende "
        "sous chacun (son nom, ou les champs du renommage en lot) et une barre d'échelle graphique sur chaque "
        "page. Les images sont incluses : un fichier SVG peut être envoyé seul. La page est d'abord décrite comme "
        "une liste de formes en millimètres (Drawing), puis écrite en SVG ou dessinée avec Pillow pour l'aperçu : "
        "les deux montrent toujours la même chose. Usage : py -3 gerbil_plates.py DOSSIER_RESULTATS [--ratio 2] "
        "[--page A4] [--landscape] [-o DOSSIER].",
    "gerbil_plates.py:ScaleBar": "La barre d'échelle graphique, à la manière des mises en page de QGIS. Longueurs en "
        "centimètres réels, dimensions sur le papier en millimètres, textes en points.",
    "gerbil_plates.py:PlateSettings": "Tous les réglages des planches (page, échelle, légendes, titre, dessins, "
        "options) et la barre d'échelle ; enregistrés en JSON (réglages de l'interface, plates_settings.json).",
    "gerbil_plates.py:PlateSettings.from_dict": "Les réglages reconstruits à partir d'un dictionnaire (réglages "
        "enregistrés) ; les clés inconnues sont ignorées, pour que les anciens fichiers se chargent encore.",
    "gerbil_plates.py:PlateSettings.to_dict": "Les réglages en dictionnaire (pour les enregistrer en JSON).",
    "gerbil_plates.py:PlateSettings.page_size": "Largeur et hauteur de la page en mm, tournées en paysage.",
    "gerbil_plates.py:Item": "Un objet détouré d'un dossier de résultats : nom de sortie, fichier TIFF, taille réelle "
        "(cm), ligne du rapport, douteux ou non, cadre de l'objet dans le TIFF, dessin trouvé pour lui.",
    "gerbil_plates.py:natural_key": "Clé de tri où les nombres comptent comme des nombres : « 2 » avant « 10 ».",
    "gerbil_plates.py:read_report": "Les lignes de outlined_report.csv, par nom de sortie (champs des photos).",
    "gerbil_plates.py:photo_size": "Largeur et hauteur (pixels) d'une photo telle qu'elle est montrée droite "
        "(orientation donnée par l'appareil).",
    "gerbil_plates.py:world_file_px_cm": "Pixels par centimètre d'une image géoréférencée (orthophoto), d'après son "
        "fichier de géoréférencement (photo.jgw, .tfw, .pgw ou .wld : la première ligne est la taille d'un pixel, "
        "prise en mètres), ou None.",
    "gerbil_plates.py:manual_px_cm": "Pixels par centimètre d'une échelle donnée à la main (deux points de la photo "
        "droite et la longueur qui les sépare), ou None.",
    "gerbil_plates.py:photo_fields": "Les champs d'une photo (renommage en lot de son dossier, "
        "gerbil_project.json) : {libellé : valeur}, ses valeurs propres remplaçant les valeurs communes. {} quand "
        "le dossier n'a pas de projet.",
    "gerbil_plates.py:collect_images": "Planches libres : les photos d'un dossier (photos de terrain, orthophotos ; "
        "JPEG, TIFF, PNG ; les résultats de Gerbil mis à part) comme objets, chacune à sa taille réelle. L'échelle "
        "d'une photo est celle donnée à la main (deux points cliqués et la longueur qui les sépare, "
        "gerbil_scales.json à côté des photos), sinon celle de son fichier de géoréférencement. Leurs champs "
        "(légendes, ordre, groupes) sont ceux du renommage en lot du dossier. Renvoie (objets, noms des photos "
        "sans échelle).",
    "gerbil_plates.py:collect": "Les objets détourés d'un dossier de résultats, avec leur taille réelle (d'après la "
        "résolution du TIFF).",
    "gerbil_plates.py:field_value": "La valeur d'une colonne du rapport pour l'objet : son nom exact, sinon les mêmes "
        "lettres et chiffres (casse, espaces et soulignés mis à part), sinon un champ du renommage qui se termine "
        "ainsi (« number » pour « Object number »).",
    "gerbil_plates.py:caption_text": "La légende d'un objet : le modèle avec {champ} remplacé par ses valeurs.",
    "gerbil_plates.py:report_fields": "Les champs utilisables pour l'ordre, les groupes et les légendes.",
    "gerbil_plates.py:Drawing": "Une page décrite comme des formes en millimètres, par calque : écrite en SVG "
        "(write_svg) ou dessinée avec Pillow pour l'aperçu (render), pour que les deux montrent toujours la "
        "même chose.",
    "gerbil_plates.py:Drawing.__init__": "Une page vide de largeur × hauteur mm.",
    "gerbil_plates.py:Drawing.add": "Ajoute une forme (un tuple : nature, coordonnées en mm, style) à un calque.",
    "gerbil_plates.py:pil_font": "Une police Pillow de la famille donnée, à une taille en pixels (gardée en mémoire), "
        "pour l'aperçu et pour mesurer les textes.",
    "gerbil_plates.py:text_width_mm": "La largeur d'un texte sur le papier (mesurée avec la police à 100 px par mm).",
    "gerbil_plates.py:svg_escape": "Protège un texte pour le SVG / XML.",
    "gerbil_plates.py:num": "Un nombre écrit court pour le SVG (3 décimales au plus, sans zéros de fin).",
    "gerbil_plates.py:write_svg": "Écrit un Drawing en fichier SVG en millimètres, un calque Inkscape / Illustrator par "
        "calque du dessin, les calques masqués masqués.",
    "gerbil_plates.py:svg_shape": "Une forme du dessin en SVG : rectangle, polygone / ligne, texte, texte vertical, "
        "image (PNG inclus en base64) ou dessin (SVG imbriqué).",
    "gerbil_plates.py:render": "La page en image Pillow (aperçu) ; les calques masqués seulement avec show_hidden.",
    "gerbil_plates.py:bar_geometry": "La longueur (cm réels) et les segments de la barre : donnés, ou choisis pour "
        "qu'elle reste sous max_mm.",
    "gerbil_plates.py:fmt": "Un nombre écrit sans décimales inutiles (3, 1,5).",
    "gerbil_plates.py:draw_bar": "Dessine la barre avec son coin supérieur gauche en (x0, y0), étiquettes comprises. "
        "Renvoie (largeur, hauteur).",
    "gerbil_plates.py:bar_size": "Largeur et hauteur d'une barre d'échelle, mesurées en la dessinant sur une page vide.",
    "gerbil_plates.py:inkscape": "La ligne de commande d'Inkscape, s'il est installé (il convertit .ai / .pdf / .eps "
        "et fait les aperçus).",
    "gerbil_plates.py:_cached": "Le chemin d'un fichier dans le cache des dessins, nommé d'après le chemin, la taille "
        "et la date de la source (un dessin modifié est de nouveau converti).",
    "gerbil_plates.py:drawing_svg": "Le SVG d'un dessin : le fichier lui-même, ou sa conversion par Inkscape (en "
        "cache). None si impossible.",
    "gerbil_plates.py:drawing_png": "L'image d'un dessin pour l'aperçu (Inkscape, en cache), ou None.",
    "gerbil_plates.py:_length_mm": "Une longueur SVG (« 12.5mm », « 300pt », « 800 ») en mm (pixels à 96 par pouce).",
    "gerbil_plates.py:svg_root": "(balise ouvrante de la racine <svg>, contenu) d'un document SVG.",
    "gerbil_plates.py:svg_size_mm": "Largeur et hauteur du dessin sur son papier (mm), d'après width / height de la "
        "racine (sinon viewBox à 96 px par pouce).",
    "gerbil_plates.py:norm": "Une valeur comparée sans casse, espaces, ponctuation ni zéros de tête (« 0187 » = "
        "« 187 »).",
    "gerbil_plates.py:attach_drawings": "Chaque objet reçoit le dessin du même objet trouvé dans le dossier des "
        "dessins : un dessin dont le nom (sans les suffixes de Gerbil) est le nom de sortie (modèle « {name} »), "
        "ou dont les champs, lus avec le modèle (par ex. {site}_{number}), sont ceux de l'objet (zéros de tête "
        "ignorés).",
    "gerbil_plates.py:Placed": "Un objet placé sur une planche : sa photo (x, y, l, h en mm), légende, échelle, cadre "
        "du dessin et cadre photo + dessin.",
    "gerbil_plates.py:sort_items": "Les objets triés par groupe, puis par le champ d'ordre, puis par nom.",
    "gerbil_plates.py:page_room": "La largeur et la hauteur (mm) qu'un objet et sa légende peuvent prendre sur une "
        "page avec ces réglages.",
    "gerbil_plates.py:parse_ratio": "« 1/3 », « 1:3 », « 3 » → 3 (planche au 1:3) ; « 2/3 » → 1,5.",
    "gerbil_plates.py:material_ratio": "L'échelle donnée par la matière de l'objet (material_ratios : « mot=1/3 ; … », "
        "le mot cherché dans la matière), ou None.",
    "gerbil_plates.py:object_mm": "La taille sur le papier d'un objet au 1:r (photo, et son dessin à côté) : "
        "(largeur, hauteur, largeur et hauteur de la photo, largeur et hauteur du dessin) en mm.",
    "gerbil_plates.py:object_ratio": "L'échelle d'un objet : celle choisie pour lui, sinon celle de sa matière "
        "(by_material), sinon celle de la planche ; et, quand il ne tient pas sur la page (fit_large), la première "
        "échelle usuelle à laquelle il tient.",
    "gerbil_plates.py:layout": "Les pages d'objets placés, une échelle par page : d'abord les objets à l'échelle de la "
        "planche, puis ceux réduits (trop grands, ou une échelle choisie pour eux), chaque échelle sur ses propres "
        "pages avec sa propre barre. Renvoie (pages, avertissements) ; une page est (groupe, [Placed], échelle).",
    "gerbil_plates.py:layout_one": "Les pages d'objets placés à une seule échelle (ou à celle que ratio_of donne à "
        "chacun, l'échelle étant alors écrite dans les légendes ; « bars » barres empilées en bas) : rangées "
        "remplies de gauche à droite, centrées, les images d'une rangée alignées sur leur bord inférieur, le "
        "dessin à côté de la photo, les légendes dessous. Renvoie (pages, avertissements).",
    "gerbil_plates.py:load_image": "L'image de l'objet à « dpi » sur le papier (jamais agrandie).",
    "gerbil_plates.py:page_drawing": "Le Drawing d'une page. images : True (fichiers lus au dpi de la planche), False "
        "(cadres gris) ou une fonction (objet, l_mm, h_mm) → image (l'interface donne ses vignettes en mémoire).",
    "gerbil_plates.py:draw_measures": "Largeur et hauteur de l'objet (cm réels, tel qu'il est posé sur la planche) en "
        "lignes de cote, au-dessus et à gauche, sur le calque masqué « Measurements » : des repères de mise en "
        "page, pas des données.",
    "gerbil_plates.py:plate_text": "Le titre ou le nom de fichier d'une planche : {page}, {pages}, {group} et {scale} "
        "remplacés (page sur 2 chiffres et échelle écrite 1-2 pour les fichiers, 1:2 dans un titre).",
    "gerbil_plates.py:plate_file_names": "Les noms de fichier des planches (sans dossier) : d'après le modèle, les "
        "caractères interdits dans un nom Windows remplacés par « _ » ; le numéro de page ajouté si le modèle "
        "n'en a pas.",
    "gerbil_plates.py:pdf_name": "Le nom du PDF qui réunit toutes les pages : le modèle des noms de fichiers sans "
        "son numéro de page (« QSR25_pl{page} » → QSR25_pl.pdf), « default » quand il n'en reste rien.",
    "gerbil_plates.py:save_pages": "Écrit des pages : « drawings » donne, pour chaque page, une fonction dpi → "
        "Drawing ; « names » leurs noms de fichiers (.svg). Chaque page en SVG, TIFF et / ou JPEG, et toutes "
        "dans un seul PDF (réglage pdf), les pages étant des images à raster_dpi. Renvoie les fichiers écrits.",
    "gerbil_plates.py:write_figures": "figures.csv : la liste des figures d'un rapport, une ligne par planche "
        "(numéro, fichier, titre, légende tirée des légendes de ses objets, échelle, crédit, groupe). S'ouvre "
        "dans Excel, à coller dans le rapport.",
    "gerbil_plates.py:write_contact_sheets": "Planches-contact : toutes les photos d'un dossier (JPEG, TIFF, PNG ; "
        "les résultats de Gerbil mis à part) sur des pages, s.contact_columns par rangée, chacune ajustée dans "
        "sa case (pas à l'échelle) avec sa légende, par groupe si on le demande (l'US par exemple), chaque "
        "groupe commençant une rangée ou une page. Page, marges, titre, polices et fichiers écrits comme pour "
        "les planches. Renvoie (fichiers, avertissements).",
    "gerbil_plates.py:write_plates": "Écrit plate_01.svg, plate_02.svg… Renvoie (liste des fichiers, "
        "avertissements).",
    "gerbil_plates.py:main": "La ligne de commande des planches : options ou fichier de réglages, puis write_plates.",

    # ======================================================================== gerbil_tools.py
    "gerbil_dng.py:__module__": "La conversion des photos RAW en DNG, avec leurs métadonnées et leurs nouveaux noms "
        "(le protocole « Convert RAW to DNG » de la mission MAFKF / QSR, repris dans Gerbil) : date de prise de vue, "
        "conversion par Adobe DNG Converter sous le nom du renommage en lot, XMP voisin intégré, informations du "
        "projet écrites en IPTC, aperçu JPG, rapport CSV. Les RAW ne sont jamais modifiés ; relancer ne refait que "
        "ce qui manque.",
    "gerbil_dng.py:find_converter": "Adobe DNG Converter (Windows), ou None.",
    "gerbil_dng.py:find_exiftool": "ExifTool : celui donné, sinon à côté de Gerbil (dossier « exiftool », tel que "
        "sorti de son zip), sinon dans un dossier 1_Commons d'un dossier donné ou d'un dossier au-dessus (là où la "
        "mission le range), sinon dans le PATH.",
    "gerbil_dng.py:ExifTool": "Un seul processus ExifTool pour tout le traitement (mode -stay_open), les commandes "
        "envoyées par son entrée.",
    "gerbil_dng.py:ExifTool.__init__": "Lance ExifTool en mode -stay_open.",
    "gerbil_dng.py:ExifTool.run": "Lance une commande ; renvoie (sortie, erreurs) - les erreurs arrivent dans le même "
        "flux, avant le repère {readyN} qu'ExifTool écrit quand la commande est faite.",
    "gerbil_dng.py:ExifTool.json": "Le premier objet d'une réponse JSON (-j), ou {}.",
    "gerbil_dng.py:ExifTool.close": "Arrête ExifTool (la version « (-k) » attend la touche Entrée).",
    "gerbil_dng.py:problem": "La première ligne d'erreur ou d'avertissement d'ExifTool, en quelques mots.",
    "gerbil_dng.py:list_raws": "Les photos RAW d'un dossier et de ses sous-dossiers (les dossiers écrits par la "
        "conversion mis à part).",
    "gerbil_dng.py:project_of": "Le renommage en lot qui s'applique à une photo : le gerbil_project.json de son "
        "dossier, sinon d'un dossier au-dessus, jusqu'au dossier donné. Renvoie (projet ou None, son dossier).",
    "gerbil_dng.py:find_sidecar": "Le XMP voisin d'un RAW : IMG.xmp ou IMG.CR3.xmp, ou None.",
    "gerbil_dng.py:metadata_args": "Les arguments d'ExifTool qui écrivent les champs IPTC du projet : un champ donné "
        "remplace celui déjà dans le fichier, les mots-clés (et leur hiérarchie) s'ajoutent à ceux qui y sont.",
    "gerbil_dng.py:say": "Une ligne d'avancement, écrite tout de suite (l'interface la lit au fur et à mesure).",
    "gerbil_dng.py:convert": "Convertit les photos RAW des dossiers donnés ; écrit une ligne par photo (comme le "
        "moteur, pour que l'interface la lise) et conversion_report_<date>.csv à la racine de chaque dossier. "
        "Renvoie 0, ou 1 quand Adobe DNG Converter manque.",
    "gerbil_dng.py:convert_folder": "Convertit un dossier (voir convert).",
    "gerbil_dng.py:main": "La ligne de commande.",
    "gerbil_tools.py:__module__": "Les outils : inventaire d'un dossier de documentation en CSV (photos, dessins, "
        "modèles 3D) et vignettes en lot pour les bases de données. Inventaire : une ligne par fichier, les "
        "colonnes choisies (fichier, dossier, type, taille, date, champs lus dans le nom avec un modèle comme "
        "{site}_{us}_{number}, taille de l'image, résolution, date de prise de vue, appareil) ; la ligne "
        "PowerShell qui fait la même chose (sans les informations d'image) est donnée aussi, pour apprendre. "
        "Vignettes : une copie réduite de chaque image (PNG avec transparence, ou JPEG sur blanc), la marge "
        "transparente des objets détourés coupée.",
    "gerbil_tools.py:kind_of": "Le type d'un fichier d'après son extension : photos, dessins, 3d, ou None.",
    "gerbil_tools.py:template_regex": "{site}_{us}_{number} → ^(?<site>.+?)_(?<us>.+?)_(?<number>.+?)$ (champs, texte "
        "fixe gardé). Renvoie (motif Python, motif PowerShell / .NET, noms des champs).",
    "gerbil_tools.py:list_files": "Les fichiers des types choisis dans les dossiers (sous-dossiers si on le veut, "
        "dossiers de travail de Gerbil exclus).",
    "gerbil_tools.py:image_info": "Taille, résolution, date de prise de vue et appareil d'une image (vides si elle "
        "est illisible).",
    "gerbil_tools.py:inventory": "Écrit l'inventaire ; renvoie (nombre de lignes, colonnes).",
    "gerbil_tools.py:ps_quote": "Un texte entre apostrophes pour PowerShell (apostrophes doublées).",
    "gerbil_tools.py:powershell_line": "Le même inventaire en PowerShell (colonnes du fichier et champs du nom ; pas "
        "d'informations d'image).",
    "gerbil_tools.py:sha256_of": "La somme de contrôle SHA-256 d'un fichier (lu par blocs de 1 Mo).",
    "gerbil_tools.py:has_metadata": "Vrai quand une image contient un paquet XMP ou des données IPTC (cherchés dans "
        "son premier et son dernier mégaoctet).",
    "gerbil_tools.py:project_rule": "La règle de nommage du renommage en lot d'un dossier (gerbil_project.json), "
        "compilée comme PowerShell la lit (sans tenir compte de la casse, groupes nommés .NET), ou None.",
    "gerbil_tools.py:deposit": "Contrôle un dossier avant son versement dans un service d'archives, sans rien y "
        "modifier. Pour chaque fichier (sous-dossiers compris, dossiers de travail de Gerbil mis à part) : son "
        "format d'après la liste acceptée, son nom (sans espace, accent ni caractère spécial ; règle de nommage "
        "du projet pour les photos), un fichier vide, un chemin trop long, le même contenu présent deux fois "
        "(SHA-256). Écrit l'inventaire (deposit_inventory.csv), les sommes de contrôle (checksums.sha256) et un "
        "rapport (deposit_report.txt, en français ou en anglais).",
    "gerbil_tools.py:thumbnails": "Écrit NOM_thumb.png / .jpg (plus grand côté = « size ») dans le dossier de sortie "
        "(par défaut un dossier « thumbnails » dans chaque dossier source). Renvoie la liste des fichiers écrits.",
    "gerbil_tools.py:main": "La ligne de commande : « inventory » ou « thumbnails ».",

    # ======================================================================== packaging/gerbil_setup.pyw
    "packaging/gerbil_setup.pyw:__module__": "L'installateur (Gerbil_Setup.exe, construit par build_exe.bat). Un seul "
        "fichier à envoyer : il contient toute la version .exe (Gerbil.zip) et l'installe pour l'utilisateur, "
        "sans droits d'administrateur : dans %LOCALAPPDATA%\\Programs\\Gerbil (ou un autre dossier), raccourcis "
        "dans le menu Démarrer et, si on veut, sur le bureau, entrée dans « Applications installées » de Windows "
        "(et Uninstall.bat dans le dossier) pour le désinstaller. Réinstaller par-dessus met à jour ; les modèles "
        "d'IA déjà téléchargés sont gardés. Les photos et les résultats ne sont jamais touchés.",
    "packaging/gerbil_setup.pyw:version": "La version de Gerbil, lue dans version.txt (inclus) ou dans gerbil.py.",
    "packaging/gerbil_setup.pyw:payload": "Le Gerbil.zip à installer (dans l'installateur, ou donné avec --zip pour "
        "les tests).",
    "packaging/gerbil_setup.pyw:running": "Les programmes Gerbil ouverts en ce moment.",
    "packaging/gerbil_setup.pyw:members": "Les fichiers de l'archive, sans le dossier « Gerbil » du haut : [(info, "
        "chemin relatif)].",
    "packaging/gerbil_setup.pyw:check_folder": "None si le dossier peut recevoir Gerbil, sinon la raison. Un dossier "
        "qui contient autre chose que Gerbil est refusé, car la mise à jour supprime les anciens fichiers du "
        "programme.",
    "packaging/gerbil_setup.pyw:install": "Installe : supprime les fichiers de la version précédente (pas les modèles "
        "d'IA), extrait l'archive avec une progression, écrit Uninstall.bat et la liste des fichiers, crée les "
        "raccourcis et l'entrée de désinstallation de Windows.",
    "packaging/gerbil_setup.pyw:register": "L'entrée dans « Applications installées » de Windows (pour l'utilisateur "
        "seul).",
    "packaging/gerbil_setup.pyw:Setup": "La fenêtre de l'installateur.",
    "packaging/gerbil_setup.pyw:Setup.__init__": "La fenêtre : dossier, raccourci sur le bureau, bouton Install, "
        "progression.",
    "packaging/gerbil_setup.pyw:Setup.browse": "Choisit le dossier ; un dossier parent reçoit un dossier « Gerbil ».",
    "packaging/gerbil_setup.pyw:Setup.start": "Vérifie le dossier et que Gerbil est fermé, puis installe dans un fil "
        "d'exécution séparé (la fenêtre reste réactive).",
    "packaging/gerbil_setup.pyw:Setup.finished": "Fin de l'installation : erreur affichée, ou « Open Gerbil » proposé.",
    "packaging/gerbil_setup.pyw:Setup.launch": "Lance le Gerbil installé (dans un environnement propre) et ferme.",
    "packaging/gerbil_setup.pyw:main": "Ouvre la fenêtre de l'installateur (nette sur les écrans haute résolution).",

    # ======================================================================== tests
    "tests/synthetic.py:__module__": "Des photos synthétiques pour les tests : un tesson et une échelle à damier "
        "imprimée (cases de 1 cm, deux rangées), sur fond clair ou sur feutre sombre (avec une étiquette papier). "
        "Rien de réel : le dépôt ne contient aucune photo.",
    "tests/synthetic.py:sherd_polygon": "Le contour irrégulier d'un tesson inventé (un polygone).",
    "tests/synthetic.py:scale_image": "Une échelle à damier : deux rangées de cases de 1 cm × 0,5 cm, noires et "
        "blanches, sur un carton blanc.",
    "tests/synthetic.py:photo": "(image RVB, masque du tesson, px/cm) : le tesson en haut au milieu, l'échelle "
        "dessous ; avec shadow, le tesson projette une ombre douce vers le bas et la droite.",
    "tests/test_gerbil.py:__module__": "Les vérifications automatiques de Gerbil sur des photos synthétiques : "
        "échelle, détourage, étiquettes sur fond sombre, échelles apprises, métadonnées IPTC, planches, "
        "inventaire. Lancer : py -3 -m pytest tests.",
    "tests/test_gerbil.py:save": "Enregistre une photo synthétique.",
    "tests/test_gerbil.py:run": "Lance le moteur sur un dossier de test (sans PSD) et renvoie les lignes du rapport.",
    "tests/test_gerbil.py:number": "Lit un nombre du rapport (virgule décimale).",
    "tests/test_gerbil.py:light": "Le lot partagé de photos synthétiques sur fond clair, traité une fois.",
    "tests/test_gerbil.py:test_scale_read_exactly": "L'échelle à damier est trouvée et lue à 0,5 % près (100 px/cm), "
        "longueur 10 cm.",
    "tests/test_gerbil.py:test_cutout_matches_the_sherd": "Le détourage a la surface du vrai tesson à 3 % près, et le "
        "TIFF est à 254 ppp (100 px/cm) : la vraie taille.",
    "tests/test_gerbil.py:test_dark_background_label_discarded": "Sur feutre sombre, l'étiquette papier est écartée, un "
        "seul morceau est gardé, sans liseré sombre (surface à 4 % près).",
    "tests/test_gerbil.py:test_no_scale_still_discards_the_scale": "Sans échelle (--no-scale), l'échelle de la "
        "photo est quand même écartée : un seul morceau, le tesson, à 3 % près de sa vraie surface.",
    "tests/test_gerbil.py:test_cast_shadow_removed": "Une ombre portée douce est retirée : le détourage a la "
        "surface du tesson seul, à 3 % près.",
    "tests/test_gerbil.py:network": "Tient lieu de réseau BiRefNet : il répond « objects » (le masque de ce qu'il "
        "verrait comme objets).",
    "tests/test_gerbil.py:test_cutout_drawn_from_the_ai": "Le réseau voit le tesson et l'étiquette comme objets, "
        "ni l'ombre ni l'échelle. Gerbil doit écarter l'étiquette et tracer le bord du tesson d'après la photo.",
    "tests/test_gerbil.py:test_white_object_kept_by_the_ai": "Un tesson de la couleur du fond : la règle de couleur "
        "ne le voit pas, le réseau si.",
    "tests/test_gerbil.py:test_plates_tiff_and_jpeg": "Les planches s'écrivent aussi en TIFF et en JPEG, à la "
        "taille de la page et à la résolution demandée.",
    "tests/test_gerbil.py:test_free_plates_of_photos": "Des photos entières sur des planches à une échelle "
        "commune : échelle donnée par deux points ou par un fichier de géoréférencement ; une photo sans échelle "
        "est laissée de côté ; les champs du dossier font les légendes.",
    "tests/test_gerbil.py:pdf_pages": "Le nombre de pages d'un PDF écrit par Pillow (le dernier arbre de pages "
        "écrit : les pages sont ajoutées une à une).",
    "tests/test_gerbil.py:test_plates_pdf_and_list_of_figures": "Les planches en un seul PDF nommé d'après le "
        "modèle, et la liste des figures (numéro, titre, légende, échelle, crédit).",
    "tests/test_gerbil.py:test_contact_sheets": "Sept photos, deux par rangée, groupées par un champ : une page par "
        "groupe, toutes les pages dans un seul PDF.",
    "tests/test_gerbil.py:test_check_before_a_deposit": "Formats, noms, fichier vide, même contenu deux fois ; "
        "inventaire, sommes de contrôle et rapport ; rien n'est modifié.",
    "tests/test_gerbil.py:test_names_checks_and_keywords_of_a_profile": "Un renommage en lot tel qu'un profil le "
        "donne : le bâtiment au plus petit numéro dans le nom, les valeurs contrôlées comme les champs le demandent, "
        "les mots-clés d'un arbre écrits avec leur hiérarchie.",
    "tests/test_gerbil.py:test_list_of_raw_photos": "Les photos RAW d'un dossier et de ses sous-dossiers, sans ce que "
        "la conversion a écrit.",
    "tests/test_gerbil.py:test_raw_converted_to_dng": "Une vraie conversion : DNG et JPG sous le nouveau nom, le XMP "
        "voisin et le projet dans le DNG (quand Adobe DNG Converter, ExifTool et une photo RAW sont là).",
    "tests/test_gerbil.py:test_naming_refresh_and_extension_case": "Après un changement du renommage en lot, les "
        "alertes des noms et la casse des extensions suivent sans retraiter la photo ; un nouveau nom demande un "
        "retraitement.",
    "tests/test_gerbil.py:test_colours_balanced_on_a_white": "Une photo avec une dominante : équilibrée sur le "
        "blanc de son échelle, le tesson retrouve sa couleur ; le détourage est le même avec et sans la "
        "correction ; sans le blanc demandé, rien ne change.",
    "tests/test_gerbil.py:test_colours_balanced_on_a_chart_of_patches": "Une charte du genre SpyderCheckr (cadre "
        "noir, colonne de gris, couleurs) à côté du tesson, sous une lumière chaude : la charte est écartée, sa "
        "case blanche est trouvée parmi des gris, un jaune et des teintes pastel, et le tesson retrouve sa "
        "couleur.",
    "tests/test_gerbil.py:test_learned_scale": "Une échelle apprise est retrouvée sur une autre photo, à 0,5 % près.",
    "tests/test_gerbil.py:test_iptc_and_lossless_jpeg": "Les champs IPTC sont remplis d'après le modèle, et le XMP "
        "inscrit dans un JPEG laisse son image identique pixel pour pixel.",
    "tests/test_gerbil.py:test_plates_svg": "La planche SVG est en A4 (210 × 297 mm) et l'objet y a sa vraie taille au "
        "1:2.",
    "tests/test_gerbil.py:test_inventory_and_powershell": "L'inventaire CSV lit les champs des noms, et la ligne "
        "PowerShell est construite (Get-ChildItem, $Matches, Export-Csv).",

    "gerbil_gui.pyw:load_fonts": "Les polices de l'interface : celles du dossier fonts (chargées pour ce programme seulement), sinon les plus proches installées (Garamond, Cambria, Georgia, Courier New).",
    "gerbil_gui.pyw:system_lang": 'fr quand Windows est en français, sinon en.',
    "gerbil_gui.pyw:T": "Le texte dans la langue de l'interface : T(français, anglais).",
    "gerbil_gui.pyw:tr": "Un texte anglais des fenêtres, en français quand l'interface est en français (traductions de gerbil_lang_fr.py).",
    "gerbil_gui.pyw:choice_text": "Un choix d'un réglage en clair, dans la langue de l'interface (sinon la valeur "
        "elle-même).",
    "gerbil_gui.pyw:ContactWindow": "Planches-contact (gerbil_plates.write_contact_sheets) : toutes les photos "
        "d'un dossier sur des pages, avec leur nom.",
    "gerbil_gui.pyw:ContactWindow.__init__": "La fenêtre des planches-contact : dossier, page, photos par rangée, "
        "titre, légende, groupe, fichiers.",
    "gerbil_gui.pyw:ContactWindow.fields": "Les champs du renommage en lot du dossier, proposés pour les groupes.",
    "gerbil_gui.pyw:ContactWindow.browse": "Choisit le dossier.",
    "gerbil_gui.pyw:ContactWindow.run": "Écrit les planches-contact dans un fil d'exécution.",
    "gerbil_gui.pyw:ContactWindow.done": "Planches-contact écrites : message, dossier ouvert.",
    "gerbil_gui.pyw:DepositWindow": "Contrôle d'un dossier avant son versement dans un service d'archives "
        "(gerbil_tools.deposit) : formats, noms, métadonnées, inventaire et sommes de contrôle ; rien n'est "
        "modifié dans le dossier.",
    "gerbil_gui.pyw:DepositWindow.__init__": "La fenêtre du versement : dossier, formats acceptés.",
    "gerbil_gui.pyw:DepositWindow.browse": "Choisit le dossier.",
    "gerbil_gui.pyw:DepositWindow.run": "Contrôle le dossier dans un fil d'exécution (les sommes de contrôle des "
        "gros fichiers prennent du temps).",
    "gerbil_gui.pyw:DepositWindow.done": "Dossier contrôlé : message, rapport ouvert.",
    "gerbil_gui.pyw:option_value": 'Un réglage sous une forme comparable (les champs donnent du texte).',
    "gerbil_gui.pyw:help_text": "La bulle d'aide d'un réglage, dans la langue de l'interface.",
    "gerbil_gui.pyw:scale_text": "La partie « échelle » d'une ligne du moteur (« checkerboard 10 cm, 100.00 px/cm, 1.3 s ») en quelques mots : « damier 10 cm ».",
    "gerbil_gui.pyw:doubt_text": "Un doute ou une remarque du moteur en quelques mots, dans la langue de l'interface (« Échelle non trouvée »).",
    "gerbil_gui.pyw:Mire": "La barre de progression dessinée comme une échelle archéologique : deux rangées de cases qui s'encrent à mesure que les photographies sont traitées. Elle répond comme une barre ttk : configure(maximum=, value=, mode=), start(), stop().",
    "gerbil_gui.pyw:Mire.__init__": "Une échelle vide (le canevas prend la largeur qu'on lui donne).",
    "gerbil_gui.pyw:Mire.configure": 'maximum, value et mode sont ceux de la barre ; le reste va au canevas.',
    "gerbil_gui.pyw:Mire.start": 'Échelle animée tant que la durée du travail est inconnue (installation).',
    "gerbil_gui.pyw:Mire.stop": "Arrête l'animation.",
    "gerbil_gui.pyw:Mire._draw": "Les cases : encrées (violet / blanc) jusqu'à la valeur, claires (blanc / lilas) au-delà.",
    "gerbil_gui.pyw:App._rail": 'La colonne des étapes : la gerbille, le nom, les cinq étapes, les crédits et les langues.',
    "gerbil_gui.pyw:App.show_page": "Affiche la page de l'étape i et la marque dans la colonne.",
    "gerbil_gui.pyw:App._card": 'Une carte blanche à fin bord, posée sur le papier carroyé.',
    "gerbil_gui.pyw:App._section": 'Un petit titre en capitales de machine à écrire.',
    "gerbil_gui.pyw:App._page": "Une page : son titre dessiné sur le papier, ses cartes et ses boutons d'action.",
    "gerbil_gui.pyw:App._layout": 'Le papier carroyé et la page affichée, ajustés à la taille de la fenêtre.',
    "gerbil_gui.pyw:App._page_sources": 'Étape 01 : les dossiers et photographies à traiter, et le profil de site.',
    "gerbil_gui.pyw:App._page_naming": 'Étape 02 : les noms des fichiers produits et les informations des photographies (renommage en lot).',
    "gerbil_gui.pyw:App._page_processing": 'Étape 03 : réglages, Lancer, progression sur la mire, tableau des résultats.',
    "gerbil_gui.pyw:App._page_review": 'Étape 04 : les photographies à revoir, avec leur problème, et la fenêtre de vérification.',
    "gerbil_gui.pyw:App._page_publication": 'Étape 05 : planches, inventaire, vignettes.',
    "gerbil_gui.pyw:App._options": "Les réglages essentiels, l'emplacement des résultats et les réglages modifiés par rapport au défaut ; les autres dans la fenêtre « Réglages avancés ».",
    "gerbil_gui.pyw:App._option_widgets": 'Cases à cocher, listes et champs numériques des réglages donnés, sur deux colonnes.',
    "gerbil_gui.pyw:App.advanced": 'La fenêtre des autres réglages (fichiers, traitement, échelle et mise en page, nettoyage, IA).',
    "gerbil_gui.pyw:App._changed": 'Les réglages qui diffèrent des valeurs par défaut, listés sous les réglages.',
    "gerbil_gui.pyw:App.reset_options": 'Tous les réglages remis à leur valeur par défaut (le dossier des résultats et le profil gardés).',
    "gerbil_gui.pyw:App.set_lang": 'Interface en français ou en anglais : la fenêtre est reconstruite dans cette langue.',
    "gerbil_gui.pyw:App._refresh_steps": 'Ce que la colonne des étapes dit de chaque étape (nombre de photographies, état du traitement, photographies à revoir).',
    "gerbil_gui.pyw:App._naming_summary": 'Ce que dit le projet du premier dossier : modèle, champs, photographies sans toutes leurs informations.',
    "gerbil_gui.pyw:App._open_scale": "Ouvre la fenêtre de l'échelle manuelle d'une photographie.",
    "gerbil_gui.pyw:App._scale_for_selection": "Échelle manuelle des photographies sélectionnées dans la liste à revoir (sinon de celles dont l'échelle manque).",
    "gerbil_gui.pyw:App._path_of": "Le chemin d'une photographie d'après son nom.",
    "gerbil_gui.pyw:App._row_open": "Double-clic sur un résultat : la fenêtre de l'échelle quand l'échelle est en cause, sinon la vérification.",
    "gerbil_gui.pyw:App._add_row": "Une photographie dans le tableau des résultats (et dans la liste à revoir quand elle n'est pas ok).",
    "gerbil_gui.pyw:App._toggle_log": 'Montre ou cache les détails techniques (les lignes du moteur).',

    # ---- six étapes, rien à côté des photographies (entrées nouvelles ou mises à jour)
    'gerbil.py:load_project': "Le projet de renommage d'un dossier : d'abord celui que l'interface garde en mémoire (fichier GERBIL_PROJECTS, {dossier: projet}), sinon le gerbil_project.json du dossier ; None s'il n'y en a pas. Clés : fields, template, rule, common, photos.",
    'gerbil_gui.pyw:load_project_file': "Le projet d'un dossier (dictionnaire) : son gerbil_project.json s'il y en a un, sinon celui gardé en mémoire, sinon un nouveau ; None si le fichier est illisible.",
    'gerbil_gui.pyw:save_project_file': 'Enregistre un renommage en lot : gardé en mémoire (et donné au moteur), écrit dans gerbil_project.json seulement si le dossier en a déjà un ou si on le demande (détourage : ses résultats et ses planches le lisent). La conversion inscrit tout dans les DNG.',
    'gerbil_gui.pyw:project_known': 'Vrai quand un renommage en lot existe pour ce dossier : son gerbil_project.json, ou celui gardé en mémoire.',
    'gerbil_gui.pyw:hold_project': 'Garde un renommage en lot en mémoire et les donne tous au moteur (fichier temporaire nommé par GERBIL_PROJECTS, lu par gerbil.load_project avant tout gerbil_project.json).',
    'gerbil_gui.pyw:share_columns': "Les colonnes d'un tableau gardées en proportion de sa largeur (la dernière prend le reste), pour que les remarques restent visibles.",
    'gerbil_gui.pyw:doubt_text': "Un doute ou une remarque du moteur en quelques mots, dans la langue de l'interface ; le champ et la valeur en cause sont gardés (« Valeur mal écrite : Context (SU) SU8200 », « Non renseigné : Unit »).",
    'gerbil_gui.pyw:ProjectWindow.__init__': "La fenêtre du renommage en lot : champs, modèle, règle avec son assistant, valeurs communes, tableau des photographies avec aperçu. Seules les photographies choisies à l'étape 01 sont montrées (une case montre tout le dossier). Un dossier sans renommage part du modèle du profil ; un dossier déjà converti reprend les valeurs relues dans ses DNG.",
    'gerbil_gui.pyw:ProjectWindow.toggle_all': "Tout le dossier, ou seulement les photographies choisies à l'étape 01.",
    'gerbil_gui.pyw:App': "La fenêtre principale : une colonne de six étapes (photographies sources, nommage et métadonnées puis leur relecture, détourage puis ses résultats, conversion, revue finale, publication) et la page de l'étape choisie ; elle lance le moteur et ouvre les autres fenêtres.",
    'gerbil_gui.pyw:App.project': "Le renommage en lot du dossier sélectionné (ou du dossier de la photographie donnée, sur laquelle la fenêtre s'ouvre), limité aux photographies de l'étape 01.",
    'gerbil_gui.pyw:App._collect': 'Lit les réglages ; renvoie les arguments de la ligne de commande du détourage, ou de la conversion (--dng, --jpg, --tiff).',
    'gerbil_gui.pyw:App.run': "Lance le détourage (étape 03) ou la conversion (étape 04) des photographies de l'étape 01 (ou de celles données). Avant un détourage, les renommages gardés en mémoire sont écrits.",
    'gerbil_gui.pyw:App._summary': '« 12 ok, 3 à vérifier, 1 échec » (du dernier traitement, ou des lignes données).',
    'gerbil_gui.pyw:App._rail': 'La colonne des étapes : la gerbille, le nom, les six étapes (deux avec une seconde page, en retrait), les crédits et les langues.',
    'gerbil_gui.pyw:App._page_sources': "Étape 01 : les dossiers et photographies à traiter, le profil de site et ce qu'il contient.",
    'gerbil_gui.pyw:App._page_naming': 'Étape 02 : les noms des fichiers produits et les informations des photographies (renommage en lot).',
    'gerbil_gui.pyw:App._page_processing': 'Étape 03 : réglages du détourage, Lancer, progression sur la mire, tableau des résultats.',
    'gerbil_gui.pyw:App._page_review': 'Étape 03, suite : les résultats du détourage à revoir, avec leur problème, et la fenêtre de vérification.',
    'gerbil_gui.pyw:App._page_publication': "Étape 06 : planches à l'échelle, planches libres, planches-contact, inventaire, vignettes.",
    'gerbil_gui.pyw:App._run_card': "La carte de gauche d'une page qui lance le moteur (détourage ou conversion) : mire de progression, tableau des résultats, détails techniques. Ses éléments sont gardés dans self.runs[kind].",
    'gerbil_gui.pyw:App._detail_line': "Sous un tableau : le texte entier d'une colonne pour la ligne choisie (les remarques peuvent être longues).",
    'gerbil_gui.pyw:App._use': 'Les éléments de la page du détourage ou de celle de la conversion deviennent ceux où le traitement écrit.',
    'gerbil_gui.pyw:App._page_meta': "Étape 02, suite : les métadonnées des photographies de l'étape 01 relues avant tout traitement : ce qui manque (champs obligatoires), ce qui est mal écrit, ce qui est laissé vide (signalé, sans être un problème).",
    'gerbil_gui.pyw:App._step01_photos': "Les photographies de l'étape 01, dossiers ouverts : [(dossier, nom)].",
    'gerbil_gui.pyw:App._meta_fill': "Le tableau de l'étape 02, suite : chaque photographie de l'étape 01, son nom produit et ce qu'il faut noter.",
    'gerbil_gui.pyw:App._meta_open': "Double-clic sur une photographie de l'étape 02, suite : le renommage en lot de son dossier, ouvert sur elle.",
    'gerbil_gui.pyw:App._page_convert': 'Étape 04 : les photographies écrites dans un autre format avec leurs nouveaux noms et métadonnées : RAW en DNG (Adobe DNG Converter, XMP intégrés), avec un JPG et, si on le souhaite, un TIFF 16 bits.',
    'gerbil_gui.pyw:App._page_final': 'Étape 05 : les fichiers produits (détourage, DNG, JPG, TIFF) et le contrôle avant versement.',
    'gerbil_gui.pyw:App._final_dirs': "Les dossiers où les traitements ont écrit, pour les photographies de l'étape 01.",
    'gerbil_gui.pyw:App._final_fill': "Le tableau de l'étape 05 : tous les fichiers produits.",
    'gerbil_gui.pyw:App._final_open': "Ouvre les dossiers de l'étape 05.",
    'gerbil_gui.pyw:App._profile_panel': 'Étape 01 : ce que contient le profil choisi (travail, champs, nom, mots-clés, réglages, échelles).',
    'gerbil_dng.py:__module__': "La conversion des photos RAW en DNG (protocole « Convert RAW to DNG » de la mission MAFKF / QSR) : date de prise de vue, DNG par Adobe DNG Converter sous le nom du renommage en lot, XMP du boîtier ou de Lightroom intégré, métadonnées IPTC écrites, JPG (aperçu ou pleine taille) et TIFF 16 bits si demandé, rapport CSV. Rien n'est écrit à côté des photographies : chaque DNG garde son RAW et les valeurs données (XMP « gerbil »), et une relance ne refait que ce qui a changé.",
    'gerbil_dng.py:convert': 'Convertit les photos RAW données (photos, ou dossiers avec leurs sous-dossiers) ; une ligne par photo, comme le moteur, et un rapport conversion_report_<date>.csv. jpg : « preview » (aperçu ~1024 px), « full » (développé pleine taille), « none » ; tiff : aussi un TIFF 16 bits. Renvoie 0, ou 1 sans Adobe DNG Converter.',
    'gerbil_dng.py:convert_folder': 'Convertit un dossier (voir convert) ; only : les photos à convertir, None pour toutes.',
    'gerbil_dng.py:ExifTool.json_all': "Tous les objets d'une réponse JSON d'ExifTool (-j), ou [].",
    'gerbil_dng.py:previous_outputs': "Les DNG déjà écrits dans <dossier>\\<date>\\DNG : le RAW d'où vient chacun -> (chemin du DNG, valeurs inscrites). Les DNG plus anciens sont retrouvés par le nom de leur RAW d'origine.",
    'gerbil_dng.py:read_back': "Les valeurs données dans Gerbil pour les photos d'un dossier, relues dans les DNG déjà écrits : {nom de photo (minuscules) : {champ : valeur}}.",
    'gerbil_dng.py:develop_to': 'Le DNG développé par LibRaw en pleine taille, redressé, écrit en JPEG (8 bits) ou en TIFF (16 bits).',

    # ---- thèmes (vert ou violet, clair ou sombre)
    'gerbil_gui.pyw:use_theme': "Les couleurs de l'interface : une encre (vert ou violet), claire ou sombre. Les couleurs sont nommées par leur rôle (INK, TINT, RAIL, CARD_BG…) ; les fenêtres construites ensuite les prennent.",
    'gerbil_gui.pyw:App.set_theme': 'Vert ou violet, clair ou sombre : la fenêtre est reconstruite dans ces couleurs (les autres fenêtres les prennent quand on les rouvre) ; le choix est gardé dans les réglages.',
    'gerbil_gui.pyw:App._style': 'Couleurs et polices des éléments (styles ttk, et ceux des éléments tk simples : zones de texte, listes, fenêtres), selon le thème ; communes à toutes les fenêtres.',
    'gerbil_gui.pyw:App._rail': 'La colonne des étapes : la gerbille, le nom, les six étapes (deux avec une seconde page, en retrait), les langues, les thèmes et les crédits.',

    # ---- noms sans accents, refaire avec l'IA, revue finale
    'gerbil.py:ascii_name': "Un nom sans accents ni lettres hors de l'ASCII simple : é donne e, œ donne oe, ß donne ss ; ce qui n'a pas de forme simple devient « _ » (les services d'archives refusent souvent le reste).",
    'gerbil.py:project_name': 'Le nom de sortie (sans extension) fait à partir du modèle, ou None. Les caractères interdits et les espaces deviennent « _ » (et les accents sont retirés quand le projet demande des noms sans accents, « ascii_names ») ; les séparateurs laissés par les champs vides sont fusionnés ; {champ|first} : de plusieurs valeurs, celle au plus petit numéro.',
    'gerbil_gui.pyw:ProjectWindow.ascii_changed': 'Case « Noms sans accents » cochée ou non : les noms de sortie sont recalculés.',
    'gerbil_gui.pyw:App.redo_with_ai': "Détoure à nouveau, avec l'IA, les photographies à vérifier du dernier détourage (ou celles choisies dans la liste) ; le réglage de la fenêtre reste celui d'avant.",
    'gerbil_gui.pyw:App._final_kind': "Ce qu'est un fichier de l'étape 05, en un mot (TIFF 1:1, aperçu, planche, copie de l'original…) ; None pour le laisser de côté (les fichiers du contrôle de versement).",
    'gerbil_gui.pyw:App._final_fill': "Le tableau de l'étape 05 : tous les fichiers produits avec leur nature, et leur nombre dans la colonne des étapes.",

    # ---- planches libres à l'échelle de l'étape 03, assistant de règle replié, BiRefNet
    'gerbil_plates.py:measured_scales': "Les échelles mesurées par le détourage (étape 03) pour les photographies d'un dossier : {nom de photographie (minuscules) : pixels par centimètre}, lues dans outlined_report.csv de son dossier de résultats (outlined_result à côté des photographies, ou celui donné). Seulement les photographies dont l'échelle a été trouvée.",
    'gerbil_plates.py:collect_images': 'Planches libres : les photographies d\'un dossier (terrain, orthophotos ; JPEG, TIFF, PNG ; sans les résultats de Gerbil), chacune à sa taille réelle. L\'échelle d\'une photographie est celle donnée à la main (gerbil_scales.json), sinon celle mesurée par le détourage (étape 03, son rapport), sinon celle de son fichier de géoréférencement ; values["scale_from"] dit laquelle. Les champs viennent du renommage en lot du dossier. Renvoie (objets, photographies sans échelle).',
    'gerbil_gui.pyw:PlatesWindow.results_dir': "Planches libres : le dossier de résultats du détourage quand il n'est pas à côté des photographies (son rapport donne les échelles mesurées à l'étape 03), sinon None.",
    'gerbil_gui.pyw:ProjectWindow.toggle_helper': "Ouvre ou replie l'assistant de règle.",
    'gerbil_gui.pyw:ProjectWindow.fit_head': "La partie haute (champs, valeurs communes) remise à la hauteur qu'elle "
        "demande, après un changement (assistant ouvert, champs modifiés).",
    'gerbil_gui.pyw:ProjectWindow.toggle_big_table': "Le tableau sur toute la hauteur de la fenêtre (« Agrandir le "
        "tableau », F11), ou les champs et valeurs communes remis au-dessus.",
    'gerbil_gui.pyw:App.redo_with_ai': "Détoure à nouveau, avec BiRefNet (apprentissage automatique), les photographies à vérifier du dernier détourage (ou celles choisies dans la liste) ; le réglage de la fenêtre reste celui d'avant.",

    # ---- après l'audit du versement MAFKF : IPTC de la source, numéros de vue, DNG avec perte
    'gerbil.py:source_iptc': "Les champs IPTC qu'une photographie porte déjà (Bridge, Lightroom, l'appareil) : son XMP voisin (NOM.xmp ou NOM.EXT.xmp) s'il existe, sinon le paquet XMP du fichier. {clé de IPTC_TARGETS : valeur} (listes pour les mots-clés et le créateur) ; {} s'il n'y en a pas.",
    'gerbil.py:dng_info': 'D\'un DNG : (avec perte, date de prise). Avec perte : son image pleine taille est compressée avec perte (34892, l\'option « avec perte » d\'Adobe DNG Converter), les données brutes ne sont pas gardées. (False, "") s\'il est illisible.',
    'gerbil.py:lossy_twins': "Les DNG avec perte de la liste dont la photographie (même date de prise, même dossier) est aussi là en DNG sans perte : ils n'apportent rien et leurs noms décaleraient les numéros de vue des autres. Une fraction de seconde absente vaut la seconde.",
    'gerbil.py:plan_names': "Le nom de sortie et les informations de chaque photographie, décidés avant le traitement. Deux photographies du même dossier de résultats ne peuvent pas avoir le même nom : chacune reçoit un numéro de vue, celui de son nom « NOM (n) » quand il en a un, sinon _2, _3… dans l'ordre des fichiers (avec un doute). L'IPTC que la photographie porte déjà complète celui du projet.",
    'gerbil.py:iptc_values': "Les champs IPTC d'une photographie : la correspondance du projet (sinon celle par défaut, à laquelle s'ajoutent les champs nommés creator, authors, copyright, rights, headline, description) remplie avec ses valeurs.",
}
