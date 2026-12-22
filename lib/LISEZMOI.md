# Code réutilisable des vidéos Kuroro

Copier ce dossier hors du dépôt, puis dans le script du jour :
`sys.path.insert(0, "<dossier>/lib")` et lancer avec `python3 -I`.
Ne rien mettre ici de propre au jour (texte, vidéo, son, image, clé).

## voix.py (étapes 5A, 5C, 5D)
- `budget(limit, count, reset_unix)` : dict R, T, N, B, C, ok (créneaux 7h20, 9h20, 15h20, 17h20 Paris, réserve 1 500).
- `mots_affiches(texte)` : mots affichés, signes isolés collés en espace insécable.
- `associer_voix(mots_aff, texte_voix)` : version voix de chaque mot affiché (« 200 » prend « deux cents »).
- `poids_mot(mot_voix)` : poids phonétique (kokoro-onnx Tokenizer, fr-fr).
- `lire_wav`, `decouper_phrases(x, sr, poids_phrases)` : bornes de phrases (silences 150 ms).
- `timing_mots(seg, sr, aff, voix_par_mot)` : [mot, début, fin] dans la phrase.
- `couper_normaliser(seg, sr)` : coupe les bords (garde 40 ms), ~-18 dBFS. Renvoie (seg, décalage).
- `corriger_phrases_dp(x, sr, poids)` : correction globale des frontières (silences choisis pour coller aux durées prévues, bonus aux silences longs). À contrôler en comparant les pauses à la ponctuation de chaque phrase.
- `montage_auto(phrases, parties, sr)` : pauses 0,3/0,6 puis allongement jusqu'à 61 s. Si la voix est trop courte même au maximum permis : s'il manque moins de 0,5 s, allonge seulement la fin au-delà de 2,5 s, sinon dépasse un peu (0,55/1,0 + fin). Renvoie alors "HORS_REGLE" à signaler à Arthur.
- `bouche(piste, sr, fps, nb_images)` : niveaux 0..3 par image.

## musique.py (étape 6)
- `generer(duree, changements=[t_pourquoi, t_change])` : musique « conte » ~-31 dB, pic -20 dB, fondus.
- `mixer(voix_wav, musique_wav, sortie_wav)` : voix +3 dB, sidechain, +5 dB, limiteur 0,95.
- `volumedetect(path)`.

## personnage.py
- `pose(bouche, cligne, bras, oreille)` : Kuroro (dessiné à 2x, en cache).
- `composer_bande(edition, date, t, niveau_bouche)` : bande du bas 1080x420 animée (bureau KURORO, halo, bambous).
- `fond_apercu()`, `kuroro_grand(560)` : pour l'image d'aperçu.

## symboles.py
- `symbole(nom, taille, **options)` : RGBA carré. `NOMS` donne la liste (parchemin, livre, calendrier(jour, mois), journal(titre), cerveau, calmar, cellule, fontaine, oeil, chercheur, silhouette(couleur), fiole, loupe, etc. Ajoutés le 6/12 (actu) : nageur(couleur), piscine, plot(num), drapeau_japon, drapeau_chine, jambe, podium, micro, sieste, cube_eau. Ajoutés le 6/12 : phonographe, cylindre_etain, feuille_etain, manivelle, aiguille, telegraphe, telephone, cylindre_cire, disque, enveloppe, agneau, drapeau_usa, drapeau_france, ondes, smartphone. Ajoutés le 7/12 : terre(sud_haut=True pour pôle Sud en haut), lune, capsule, astronaute, hublot, photos, frontiere. Ajoutés le 7/12 (actu F1) : voiture_f1(couleur, num), casque(couleur), damier, pneu(couleur), feux(allumes), circuit, grille, mur_pneus, route_soleil). Ajoutés le 8/12 : pluie, bougie, verre(couleur), lumignon(couleur), fenetre_lumignon(couleur), ville_nuit, colline_chapelle(nuit=True), statue_doree, crue, citoyen(couleur, bonnet). carte_france(ville=(x, y)) pose un point orange (Lyon vers (64, 58)). Ajoutés le 8/12 (actu dinosaures) : raptor(couleur, masque), dinde, crane_dino(marque=True entoure trous et jointures), fossile, desert, os, felin(type lion/tigre/leopard), sauropode. carte_monde(point=(x, y)) pose un point orange (Mongolie vers (76, 36), San Francisco vers (19, 39)). Ajoutés le 9/12 (souris) : curseur, souris_bois(roues=True vue de dessous), souris_moderne, souris_animal, console_1968, ecran_fenetres, lien, camera_video, appel_video, public (foule de dos), ordinateur (générique), brevet, pieces(barre), bambou_cadeau. Ajoutés le 9/12 (actu télescope) : telescope_spatial, hubble, miroir, galaxie, nebuleuse, champ_etoiles(n, graine), ecran_tele, exoplanete, univers(fleches), astronome (silhouette neutre).
 Ajoutés le 10/12 (mètre) : pinte(remplissage 0..1), pied, tissu, poids(texte), savant(couleur, habit 18e siècle), triangles, loi(titre), lingot(texte), feuilles. `regle(longueur, hauteur, couleur, graduations, texte)` : règle horizontale non carrée, à passer directement à `Element`.

## mise_en_page.py
- `PARTIES` : couleur et étiquette par partie (ACCROCHE, CONTEXTE, MOMENT, POURQUOI, CHANGE, SAVAIS, RETENIR, SOURCES).
- `fond_scene(partie, gauche, filigrane, mot_cle, mot_orange)` : zone 1080x1500 statique (bandeau, mot-clé, filigrane).
- `Element(img, x, y, label, t0, effet)`, `Fleche(x0,y0,x1,y1,t0)`, `Texte(...)` : objets animés, `.dessiner(im, t)`. L'étiquette se pose juste sous le dessin visible (bbox alpha).
- `etiquette(texte)`, `zoom(im, p)` (3 %), `dessiner_sous_titres(img, mots, t)` (2 lignes équilibrées, mot courant orange).
- `image_complete(illu, edition, date, t_global, bouche, mots_seq, t_seq)` : image 1080x1920.
- Grille conseillée : centres x=280/800, y=545/965. Contenu important au-dessus de y=1150.

## rendu.py (étape 7)
- `bornes_images(starts, duree)` : images de chaque séquence.
- `rendre_tout([(f(j)->image, n, sortie.mp4)], 2)` : rawvideo vers ffmpeg, 2 processus, nom temporaire puis renommage.
- `manim(script, scene, dossier)` : rend une scène Manim (1080x1500, 30 fps à régler dans le script).
- `lire_video(path, w, h)`, `concat(fichiers, sortie)`, `ajouter_son(video, wav, sortie)`, `duree(path)`, `extraire_image(video, png, t)`.

Pour la séquence Manim : fond de la même couleur que la partie, puis coller par-dessus le haut (0 à 265 px) de `fond_scene(...)` pour avoir le même bandeau et mot-clé.


Astuce : `mots_affiches` coupe aussi sur les espaces insécables. Pour un temps comme « 3 min 52 s 23 », recoller les morceaux en un seul mot affiché dans le script du jour avant `associer_voix`. `timing_mots` refuse maintenant un silence qui laisserait moins de 80 ms par mot.

Astuce (7/12) : avec Lisa (multilingual v2), chaque retour à la ligne donne une pause de 0,3 à 0,6 s. Si `decouper_phrases` et `corriger_phrases_dp` dérivent, lister les silences (`voix.silences`) et prendre comme frontières les milieux des pauses de fin de ligne, en vérifiant les écarts réel/prévu (moins de 45 %).

Astuce (8/12) : avec la config Manim 1080x1500 (frame 10.8 x 15), font_size 40 donne déjà un texte d'environ 50 px. Rester entre 40 et 66 pour les textes, sinon ils débordent.

Astuce (9/12) : `mise_en_page.PARTIES["ACCROCHE"]` porte l'étiquette « ACTU ». Pour l'édition histoire, la remplacer dans le script du jour (par exemple « LE SAVAIS-TU ? »). Après une question suivie d'une longue pause (1 s et plus), faire apparaître une flèche ou un élément sur le mot de la question pour éviter un écran vide.

Astuce (9/12) : pour un nombre affiché coupé en morceaux (« 1,5 million », « 100 000 »), recoller les mots affichés avant `associer_voix`. Un sigle lu autrement (« Space.com » dit « Space point com ») : corriger à la main la version voix du mot. Si la voix fait moins de 950 caractères effectifs, `montage_auto` passe souvent en HORS_REGLE : le signaler.

Ajoutés le 10/12 (actu serpent) : serpent(couleur, couleur2, rayure, taches, ombre=True), bocal(contenu serpent/ombre/bambou), etagere, montagne(etoile=True), foret_nuages, drapeau_mexique, carte_mexique(point=True), ecailles. `calendrier(jour="2022")` réduit maintenant le texte pour une année.

Astuce (10/12) : une séquence Manim seule paraît un peu vide. Poser par-dessus quelques `Element` (symboles, étiquette) dans la fonction qui assemble l'image, et corriger le fond Manim (écart de 1 à 3 niveaux) en ajoutant la différence avec la couleur de la partie pour éviter un bandeau visible. `manim` se lance avec un script dont les durées sont lues dans un JSON (instants des mots).

Ajoutés le 11/12 (gaz hilarant, anesthésie) : dent(douleur=True, sourire=True), sac_gaz, pince(dent=True), scene (scène de spectacle), affiche(titre), monsieur(couleur, homme vers 1840 en haut-de-forme), fauteuil (de dentiste), flacon_ether(texte), eclair(couleur), masque_gaz, lampe_bloc, epingle, rire (bulle HA HA).

Astuce (11/12) : dans `tm` (instant d'un mot), les mots avec apostrophe s'écrivent en entier (« l'éther », « d'épingle »). Les flèches verticales ou en diagonale entre la ligne du haut et du bas passent sur les étiquettes : garder des flèches horizontales (hg vers hd, bg vers bd).

Ajoutés le 12/12 (Marconi, radio transatlantique) : cerf_volant (avec fil-antenne), pylone (station radio 1901, ondes=True), poste_radio, drapeau_italie, morse_s (S = trois points), oreille, gresillement (parasites), ronfle (bulle ZZZ).

Astuce (12/12) : dans `tm` du script du jour, comparer aussi la partie après l'apostrophe (« L'inventeur » se cherche avec « inventeur »). Quand `decouper_phrases` et `corriger_phrases_dp` ne sont pas d'accord, lister les blocs parole/silence (silences de 80 ms) et fixer à la main les fins de phrase sur les silences de fin de ligne (0,4 à 0,9 s), puis vérifier les écarts (moins de 45 %).

Ajoutés le 12/12 (actu BepiColombo, Mercure) : mercure(ombre=True), mpo, mio(tourne=True), sonde_bepi(feu=True), toupie, toboggan, champ_magnetique, vent_solaire, carte_relief, coeur_fer (coupe avec noyau Fe), vertige (tournis).

Astuce (12/12 actu) : dans la scène Manim 1080x1500, garder tout le contenu entre y=4,6 (sous le bandeau) et y=-4 (au-dessus des sous-titres) et ne pas poser d'étiquette à gauche d'un objet proche du bord. Pour `tm`, un temps affiché recollé (« 23 h 47 ») se cherche sans espaces (« 23h47 »).

Ajoutés le 13/12 (Bételgeuse, interféromètre) : observatoire (coupole), telescope_ancien(poutre=True ajoute la poutre à miroirs), poutre_miroirs(ecart 0..1), franges(nettes=False : rayures effacées, découpées dans le disque), etoile_geante (supergéante rouge), orion (constellation, Bételgeuse en rouge), systeme_mars(geante=True : Bételgeuse à la place du Soleil), dome_vlt (télescopes modernes au Chili), nuage_poussiere, tige_bambou (bambou + règle), rapporteur (angle vu depuis l'œil).

Astuce (13/12) : dans la scène Manim d'une barre qui monte, prévoir une barre assez large (3,6) pour que l'étiquette tienne dedans. 130 images Manim pour une séquence de 131 : la dernière image est répétée, c'est sans souci.

Ajoutés le 13/12 (actu Géminides, étoiles filantes) : etoile_filante(couleur), pluie_filantes(graine, radiant=True : plusieurs étoiles filantes venant d'un même point), asteroide(traine=True), comete(seche=True : queue presque absente), gemeaux (constellation, Castor orange, Pollux jaune), orbite_poussiere (Soleil, orbite de la Terre et traînée de poussières), grain_feu (grain qui brûle), horizon_est (paysage nuit avec flèche EST), lune_couchante, campagne_nuit (ciel sans lumières), compteur_heure (badge « 1 h »).

Astuce (13/12) : pour une unité collée à un nombre (« 35 km », « 21 h »), recoller les mots affichés avant `associer_voix` (sinon la voix de toute la fin de phrase part sur le nombre). Avec ~1 000 caractères, Lisa donne environ 54 s de voix : `montage_auto` passe en HORS_REGLE (pauses 0,55/1,0, fin 2,5 s) pour atteindre 61 s. Si le clone du dépôt est en HEAD détachée, faire `git checkout -B main origin/main` avant `git pull --rebase`.

Ajoutés le 14/12 (Amundsen, pôle Sud) : chien (husky de traîneau), traineau, skis, tente_polaire(drapeau=True, tente Polheim avec drapeau norvégien), drapeau_norvege, drapeau_uk, explorateur(couleur, anorak à capuche fourrée, silhouette neutre), parka (habit en fourrure), carte_antarctique(point=True, routes=False), poteau_pole (poteau rayé du pôle Sud), manchot, base_polaire (base scientifique sur pilotis), couronne, lettre (feuille avec sceau), neige (paysage de glace).

Astuce (14/12) : les mots lus dans timing.json sont des listes : les convertir en tuples avant `image_complete` (sinon `taille_sous_titres` plante). Pour une séquence Manim, construire son `fond_scene` sans filigrane, sinon des bouts de filigrane restent visibles sous le bandeau collé (0 à 265 px).

Ajoutés le 14/12 (actu cross-country) : coureur(couleur, num : coureur neutre de profil avec dossard), deux_coureurs (épaule contre épaule), drapeau_espagne, drapeau_serbie, boue (parcours de cross avec fanions), ligne_arrivee (arche ARRIVÉE), photo_finish, stethoscope, lit_hopital (opération), carte_europe(point=(x, y), Belgrade par défaut, Bruxelles vers (46, 40), None pour aucun).

Astuce (14/12) : séquence Manim « même temps » = deux barres et deux compteurs (ValueTracker) qui montent ensemble, drapeaux posés en `Element` par-dessus à gauche. Avec 1 037 caractères, Lisa donne 57 s de voix et `montage_auto` tient 61,9 s avec 0,5/0,9 sans passer en HORS_REGLE.

Ajoutés le 15/12 (retour des cendres de Napoléon) : empereur (silhouette neutre, bicorne, manteau gris), roi (redingote, petite couronne), fregate (trois-mâts de guerre, drapeau français), cercueil, ile (île rocheuse isolée), tombe (dalle sous un saule, grille), invalides (bâtiment à dôme doré), sarcophage, poupees (poupées gigognes), emboites (cercueils emboîtés), char_funebre (char tiré par deux chevaux), fleuve, foule_froid (foule en manteaux et flocons).

Astuce (15/12) : un mot affiché avec trait d'union (« revient-il ») se cherche en entier dans `tm`. Frise Manim avec 4 dates proches (1821, 1840, 1861, aujourd'hui) : mettre toutes les étiquettes de dates au-dessus, l'accolade et le compteur en dessous, et une échelle de 0,145 unité par an pour garder la place à droite pour « aujourd'hui ». Avec 1 054 caractères, Lisa donne 56,7 s de voix et `montage_auto` tient 61,5 s avec 0,5/0,9 sans HORS_REGLE.

Ajoutés le 15/12 (actu épée viking copiée) : epee(couleur, cassee=True : lame brisée), lame(texte, faute=True : lettres brouillées en rouge avec « ? », sans inventer de fautes précises), viking (silhouette neutre, casque rond sans cornes, bouclier), drakkar, drapeau_finlande, drapeau_allemagne, forge (enclume, marteau, feu), fer (morceau de fer brut avec scories), carte_finlande(point=True : Pöytyä au sud-ouest, fleches=True : de la côte vers l'intérieur), tombe_viking (butte et pierres levées), sac(couleur, texte : marque inventée), croix (rouge), ateliers (petits ateliers à cheminée).

Astuce (15/12) : `bornes_images` part des débuts de phrase, et `decouper_phrases` peut placer une frontière dans la pause d'un deux-points (« fait rêver : Ulfberht »). Comparer les listes glouton et dp, et ne remplacer que des phrases consécutives en vérifiant que chaque fin = début suivant (sinon un morceau de voix disparaît). Pour une séquence où les éléments tombent en cascade, démarrer le premier à 0 (pas sur un mot) sinon l'écran reste vide au début.

Ajoutés le 16/12 (Boston Tea Party, 1773) : caisse_the(ouverte=True, texte), tasse_the, theiere(couleur), navire_marchand(caisses=True, sans drapeau), colon (silhouette neutre 1770 avec tricorne), deguise (habitant déguisé, couverture, visage noirci de suie, hache=False par défaut), cadenas(casse=True), etiquette_prix(texte, couleur, taille), urne(barre=True : pas de vote), port_ferme(texte), vagues (mer avec éclaboussure), colere (nuage rouge avec éclair), canon, carte_boston(angleterre=True).

Astuce (16/12) : frise Manim à 3 dates sur 10,8 unités de large : points à -3,2 / 0 / 3,2 et étiquettes courtes (2 mots, font_size 38), sinon elles se touchent. Une pastille Manim avec texte (« en 3 heures ») : largeur 4,9 et font_size 46. Avec 1 086 caractères, Lisa donne 60,5 s de voix brute et `montage_auto` tient 61,4 s avec 0,3/0,6 sans HORS_REGLE. `corriger_phrases_dp` avait raison partout ce jour-là (le glouton se trompait autour d'une phrase courte « Pourquoi ? »).

Ajoutés le 16/12 (actu nouvelle musaraigne du Colorado) : musaraigne(couleur : petit mammifère au long museau pointu), crane_mini(etoile=True : petit crâne de musaraigne), carte_usa(colorado=True, texas=True), piege (piège-boîte sans danger), scanner (micro-scanner), vache, piece(texte : pièce générique), balance(penche=1 : plateau droit plus lourd, -1 gauche), troupeau (prairie et clôture).

Astuce (16/12 actu) : avec 1 093 caractères, Lisa donne 57,7 s de voix brute et `montage_auto` tient 61,8 s avec 0,4/0,75 sans HORS_REGLE. Pour départager glouton et dp sur une phrase, regarder l'énergie toutes les 20 ms : compter les noyaux de syllabes entre deux silences (« le poids ! » = 2 noyaux avec une fin qui décroît). Une Arrow Manim longue paraît très fine : ajouter max_stroke_width_to_length_ratio=20.

Ajoutés le 17/12 (premier vol des frères Wright, 1903) : flyer(pilote=True, vol=True, rail=True : avion de 1903 en trois quarts, deux ailes de toile, gouvernail avant, double dérive), velo (bicyclette vers 1900), dune (dunes de bord de mer), manche_a_air (vent), helice, moteur (4 cylindres ancien), oiseau (qui penche ses ailes), aile_tordue (gauchissement), pilote_allonge (pilote à plat ventre, flèches des hanches), frere(couleur : silhouette neutre vers 1900 à casquette plate), toile (bout de toile effiloché). carte_usa accepte maintenant point=(x, y) (Kitty Hawk vers (84, 46)) et colorado=False.

Astuce (17/12) : dans `tm`, un mot à trait d'union se cherche en entier (« États-Unis »). Tester toutes les scènes (appel de scene(k) pour chaque k) avant le rendu complet, une KeyError dans un processus fait perdre le rendu. Avec 1 116 caractères, Lisa donne 59,8 s de voix brute et `montage_auto` tient 63,0 s avec 0,4/0,75 sans HORS_REGLE. Glouton et dp d'accord sauf une frontière : dp avait choisi la pause d'un deux-points (« À retenir : ») au lieu de la fin de ligne, le glouton avait raison.

Ajoutés le 17/12 (actu rat-taupe nu qui respire par la peau) : rat_taupe(bebe=True, rides=True : rongeur rose sans poils, incisives), terrier(o2=True : coupe du sol avec tunnels), respirometre (deux boîtes, tête et corps, collier au cou), peau_coupe(fleches=True : peau fine, vaisseaux dessous, bulles O2 qui entrent), molecule_o2, drapeau_canada, carte_afrique(est=True : Corne de l'Afrique en orange), goutte_humide (nuage et gouttes).

Astuce (17/12 actu) : dans `tm` du script du jour, `norm` doit retirer la virgule finale (« partout, ») mais garder celle d'un nombre (« 23,7 % »), et un pourcentage affiché (« 23,7 % », « 1 % ») se recolle en un seul mot avant `associer_voix`. Avec 1 125 caractères, Lisa donne 60,2 s de voix brute et `montage_auto` tient 63,4 s avec 0,4/0,75 sans HORS_REGLE. Glouton et dp en désaccord sur 3 frontières : dp avait raison partout (vérifié par les pauses de deux-points et de virgule en début de phrase). Pour une séquence qui commence par « Pourquoi ? » suivi d'une pause, faire apparaître 2 ou 3 éléments à 0 / 0,35 / 0,6 s, sinon l'écran reste vide.

Ajoutés le 18/12 (premier record de vitesse auto, 1898) : voiture_1898(couleur, veste, pilote=True : voiture électrique de profil, grandes roues à rayons, trappe à batteries), jamais_contente(pilote=True : voiture-obus de 1899 en métal gris), voiture_reaction(flamme=True : voiture-fusée moderne sans marque), batterie, drapeau_belgique, borne_km(texte), compteur(valeur, maxi, texte : compteur de vitesse demi-cadran), route_droite (route plate avec peupliers).

Astuce (18/12) : un nombre suivi d'une unité (« 63 km/h », « 1 200 km/h ») se recolle en un seul mot affiché avant `associer_voix` (fusionner les morceaux qui commencent par 3 chiffres ou par « km/h »). Pour `bouche`, passer nb_images = nombre exact d'images de la piste (au-delà, les tranches vides donnent un niveau 3, bouche ouverte). Avec 1 149 caractères, Lisa donne 64,6 s de voix brute et `montage_auto` tient 65,1 s avec 0,3/0,6. Glouton et dp d'accord partout. Le rendu Pillow de 20 séquences en 2 processus prend environ 30 s.

Ajoutés le 18/12 (actu galaxie primitive UMP-DLA-1) : quasar (disque orange, cœur brillant, deux jets bleus), trou_noir (sphère noire et anneau de matière), spectre(raies=True, pos=(...) : bande arc-en-ciel avec raies sombres d'absorption), atome(texte="H"/"He"/"C"/"O", couleur, barre=True : barré d'une croix rouge), galaxie_naine(n, graine : petite galaxie irrégulière), nuage_gaz(pur=True : gaz bleu clair), big_bang (éclat du début de l'univers), phare (rayé rouge et blanc, faisceau), drapeau_chili.

Astuce (18/12 actu) : avec la grille y=545/965, un symbole de 300 px en bas pose son étiquette vers y=1140-1200, sur les sous-titres. Prendre Y1=535 et Y2=915 (ou des symboles du bas de 260 px au plus). Pour une étiquette seule sous un groupe de petits symboles, utiliser `Element(Image.new("RGBA", (10, 10)), x, y, "texte", t0, label_dy=30)`. Avec 1 161 caractères, Lisa donne 63,1 s de voix brute et `montage_auto` tient 63,3 s avec 0,3/0,6. Glouton et dp en désaccord sur 2 zones : dp avait raison (vérifié avec les silences de 0,4 à 0,7 s en fin de ligne et les pauses courtes après « Le savais-tu ? » et « Sources : »). Dans `tm`, lancer le script avec un chemin absolu (os.path.abspath) sinon `sys.path` ne trouve pas lib/.

Ajoutés le 19/12 (Un chant de Noël, Dickens, 1843) : fantome(couleur), sapin, cadeau(couleur), enfant(couleur : silhouette neutre d'enfant du 19e siècle à casquette), livre_titre(titre="Un chant|de Noël", couleur, copie=True : livre fermé avec titre court, « | » pour couper la ligne), reverbere (lampe à gaz), presse (presse d'imprimerie), coffre(vide=True : ouvert et vide, sinon plein d'or), graphe_baisse (ventes qui baissent), pellicule (bobine de film), maison_noel.

Astuce (19/12) : dans le script du jour, `exec` de script.py définit une liste `S` : importer symboles sous un autre nom (`import symboles as SY`). Dans Manim, un cercle animé avec `.animate.set_fill` repasse devant son texte : donner `set_z_index(5)` aux textes posés dessus. Avec 1 186 caractères, Lisa donne 66,2 s de voix brute et `montage_auto` tient 66,3 s avec 0,3/0,6. Glouton et dp en désaccord : dp avait raison de la phrase 8 à 18 (le glouton coupait sur une virgule), le glouton avait raison de 19 à 23 (dp avait pris la pause de « Le savais-tu ? » comme fin de phrase). Carte d'Europe : Londres vers (21, 32). Pour le dernier « 6 000 », recoller les mots affichés qui commencent par 3 chiffres au nombre précédent.

Ajoutés le 19/12 (actu jumelles pandas de Beauval) : panda(bambou=True, petit=True, noeud=couleur : panda géant générique sans foulard, différent de Kuroro), bebe_panda (nouveau-né rose, ressemble à un cochon : à éviter), camion, caisse_panda(panda=True : caisse de transport à grille), zoo (arche ZOO), coeur(couleur, casse=True), repas_bambou (assiette de fête), carte_chine(point=(x, y), Chengdu vers (44, 60)), famille_panda (deux grands et un petit).

Astuce (19/12 actu) : avec 1 195 caractères, Lisa donne 65,7 s de voix brute et `montage_auto` tient 65,8 s avec 0,3/0,6. Glouton et dp en désaccord : dp avait raison de 14 à 20 (le glouton prenait la pause de fin de « Vulnérable... » trop tard), le glouton avait raison pour la phrase 3 (dp coupait sur le « ? » de « Combien de pandas vivent en France ? Zéro ! »). Règle utile : les fins de ligne de Lisa donnent des silences de 0,45 à 0,65 s, un « ? » au milieu d'une ligne de 0,3 à 0,5 s. Frise Manim à 4 dates sur 7,2 unités : décaler vers le bas l'étiquette d'une date proche (next_to DOWN 0,95) pour éviter le chevauchement.

Ajoutés le 20/12 (EBR-I, première électricité nucléaire, 1951) : batiment_brique(eclaire=True : fenêtres allumées), reacteur (cuve grise, cœur orange), ampoules(allumees=False, n=4 : fil avec ampoules), interrupteur(on=False : levier en bas), noyau(casse=True : noyau qui se coupe en deux, neutrons, éclair), generateur (turbine qui fait du courant), centrale (tour de refroidissement et dôme), mur_craie(patte=True : signatures illisibles à la craie), craie, combustible (barre à pastilles), equipe (trois savants en blouse), patte (empreinte de panda), camembert(pct).

Astuce (20/12) : dans Manim 0.19+, `rgb_to_color([...])` peut donner un remplissage noir sur Polygon/AnnularSector et sur un Text coloré. Utiliser `ManimColor("#FF8A1F")` et `.set_fill(OR, opacity=1)`. Camembert animé : `always_redraw` d'un Polygon (centre + points d'arc) lié à un ValueTracker. Ne pas faire `rm -rf` d'un dossier de travail (bloqué) : rendre Manim dans un nouveau `--media_dir`. Avec 1 227 caractères, Lisa donne 67,8 s de voix brute et `montage_auto` tient 68,1 s avec 0,3/0,6. Glouton et dp en désaccord sur 3 frontières, dp avait raison partout (le glouton coupait sur la virgule d'une date, sur les pauses des lettres « É B R » et sur la virgule de « Et là, »). Pour un sigle lu lettre par lettre (« A N S, I N L, »), donner la liste voix à la main (associer_voix prend sinon toute la fin). Pour les filigranes, un seul grand symbole pâle au centre (540, 725, 440) gêne moins que deux symboles près des étiquettes.

Ajoutés le 20/12 (actu fourmis légionnaires qui soignent leurs blessées) : fourmi(couleur, blessee=True : plaie rouge, replie=True : abdomen replié et mâchoires ouvertes, soldat=True : grandes mâchoires), soin (petite fourmi qui lèche la plaie d'une blessée, coeur), colonne (colonne de fourmis en raid sur une branche), colonie(graine : masse ronde de fourmis, nid vivant), microbe(couleur, barre=True), goutte_soin (goutte avec croix de soin), jungle (forêt tropicale), drapeau_costa_rica, carte_costa_rica (Amérique centrale, Costa Rica en orange), horloge_12h, graphe_croissance (barre verte et barre grise 32 % plus basse).

Astuce (20/12 actu) : scène Manim générique à deux barres (valeurs, compteurs, étiquettes, note en pastille orange) lue depuis un JSON : base y=-2,9, hauteur max 5,2, note à y=4,0, sinon la note passe sur le compteur de la grande barre. Dans `tm`, un pourcentage recollé se cherche sans espace (« 32% »). Avec 1 216 caractères, Lisa donne 66,0 s de voix brute et `montage_auto` tient 66,6 s avec 0,3/0,6. `corriger_phrases_dp` avait raison partout (le glouton dérivait dès la phrase 5). Une recherche « actu » sur ScienceDaily ou SFL renvoie souvent des études de plus de 48 h : vérifier la date du communiqué (EurekAlert) avant de choisir.

Ajoutés le 21/12 (premier match de basket, 1891) : ballon_basket, ballon_foot (cuir ancien lacé), peche (fruit), panier_peche(ballon=True, bambou=True, peches=True : panier en osier à fond fermé), panier_moderne (planche, cercle, filet ouvert), gymnase (gymnase de 1891, balcon et deux paniers à pêches), equipe9(couleur : 9 petits joueurs), marteau (avec clou), regle_v (règle verticale graduée), joueur(couleur : joueur neutre bras levés), balcon_recup (homme au balcon qui sort le ballon du panier), flambeau (sans logo).

Astuce (21/12) : `SeqManim.frame(j)` du script du jour lit la vidéo Manim en continu : pour une image de test au milieu, sauter les images avec next() jusqu'à j. Avec 1 241 caractères, Lisa donne 68,0 s de voix brute et `montage_auto` tient 68,0 s avec 0,3/0,6. Glouton et dp en désaccord sur une frontière : dp avait raison (le glouton coupait sur un silence de 0,15 s au milieu de la phrase après « Le savais-tu ? »).

Ajoutés le 21/12 (actu solstice d'hiver) : terre_penchee(soleil=True : rayons venant de gauche, pôle Nord penché loin du Soleil = décembre), orbite_saisons(quoi="les_deux"/"dec"/"juin" : Soleil au centre, Terre penchée en décembre à gauche et en juin à droite), soleil_bas(ete=True : arc bas d'hiver et arc haut d'été en pointillés), horizon_soleil(sens="lever"/"coucher"), nuit_lune (ciel de nuit, croissant, toits), plage (été), distance_soleil (Soleil, flèche double, petite Terre), sol_latin (parchemin SOL / STITIUM), jour_nuit_barre(jour=fraction : bande de 24 h jour/nuit).

Astuce (21/12 actu) : avec 1 278 caractères, Lisa donne 59,7 s de voix brute et `montage_auto` tient 69,9 s avec 0,3/0,6. Glouton et dp se trompaient tous les deux au début : Lisa avait enchaîné les deux premières lignes (pause de 0,19 s seulement) et dp avait mis une frontière en trop sur le deux-points de « le double : 16 h 10 ». Méthode sûre : lister les blocs parole/silence (silences de 80 ms) avec un compte de syllabes (pics d'énergie lissée), comparer au nombre de syllabes de chaque ligne, puis fixer les frontières à la main et vérifier les écarts (moins de 45 %). Dans `fond_scene`, le mot orange se compare sans ponctuation (« PENTE » et non « PENTE, »). Scène Manim « distance » : garder le compteur sous le panneau de ciel (y=-3,6) et les rayons du Soleil à l'intérieur du panneau.

Ajoutés le 22/12 (cœlacanthe, 1938) : coelacanthe(couleur, socle=True : empaillé sur socle, fossile=True : empreinte grise), empreinte (dalle de pierre avec fossile de cœlacanthe), tas_poissons (tas sur le pont, un poisson bleu dessus), chalutier (bateau de pêche années 1930), taxi_ancien (taxi noir années 1930, panneau TAXI), dame(couleur : silhouette neutre de femme années 1930, chapeau cloche), musee(texte), danger (triangle rouge « ! »), gateau(texte="100"), filet (filet de pêche plein). carte_afrique accepte maintenant point=(x, y) et points=((x, y), ...) : East London vers (58, 90), Comores vers (77, 66).

Astuce (22/12) : un nombre suivi de « mètre » (« 1,5 mètre, ») se recolle en un seul mot affiché avant `associer_voix` (sinon « cinquante » part sur le mot suivant). Un nom latin dit autrement (« Latimeria chalumnae » lu « Latiméria chaloumné ») : donner la version voix à la main. Avec 1 298 caractères, Lisa donne 72,4 s de voix brute et `montage_auto` tient 72,9 s avec 0,3/0,6. Glouton et dp d'accord partout (écarts max 17 %). Scène Manim frise sur 10,8 unités : points à ±3,3, étiquettes au-dessus (y+1,75), compteur à y=-0,7 et sous-titre à -1,8, pour laisser des `Element` en bas vers y=1065 px sans chevauchement.

Ajoutés le 22/12 (actu Haumea, planète naine) : haumea(anneau=True, coupe=True : noyau de roche sous la glace, ocean=True : couche d'eau entre les deux), ballon_rugby, neptune, pluton, lunes_haumea (deux orbites en pointillés et deux lunes), loin_neptune (Soleil, planètes, Neptune puis Haumea très loin), coupe_glace (tranche glace et roche avec flèche double), ocean_cache (tranche glace, océan, roche), mondes_glaces (trois mondes glacés avec océan), pluton_charon (orbite ronde de Charon), cible_ronde (cercle parfait).

Astuce (22/12 actu) : le filigrane `champ_etoiles` fait un carré pâle visible derrière les éléments : prendre plutôt un grand symbole sans fond (par exemple haumea ou planete à 600 px). Avec 1 245 caractères, Lisa donne 67,9 s de voix brute et `montage_auto` tient 68,4 s avec 0,3/0,6. dp avait raison partout sauf une frontière : il coupait dans la pause après « Le savais-tu ? » au lieu de la fin de ligne précédente (0,37 s). Repère : chaque fin de ligne de Lisa donne 0,35 à 0,77 s de silence. Le crédit ElevenLabs facturé était de 622 pour 1 245 caractères (remise MCP de 50 % sur la voix). Une scène Manim simple (barre de glace qui monte, compteur) se rend en moins d'une minute.
