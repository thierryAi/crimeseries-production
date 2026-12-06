# Module visuel complémentaire — Variante collage documentaire

Ce module adapte les principes de narration visuelle et de collage animé du [VOX-Style Documentary Video Workflow](https://github.com/ai-playbooks/vox-style-documentary) au programme **Les secrets derrière l’enquête**. Il se lit avec **PROMPT_MAITRE.md** : il le complète et ne le remplace pas. Le dossier factuel, les règles de prudence et l’architecture de l’émission restent ceux du prompt maître.

## Principe de combinaison

Le style collage sert à expliquer l’enquête; il ne doit jamais brouiller la frontière entre archive, preuve et illustration.

| Élément de l’émission | Traitement visuel privilégié |
|---|---|
| Présentateur en plateau ou sur le terrain | Vidéo photoréaliste, look documentaire sobre, identité et tenue continues |
| Reconstitution d’un fait solidement documenté | Reconstitution cinématographique réaliste, étiquetée à l’écran et fidèle aux seules informations connues |
| Reconstitution partiellement inconnue | Silhouette non identifiable, lieu ou objet neutre; carton indiquant les limites |
| Chronologie, carte, étapes d’enquête | Collage de papier animé, repères graphiques datés et légendes posées au montage |
| Explication d’un indice ou d’un lien entre éléments | Collage explicatif; chaque élément et chaque lien portent le statut exact : établi, rapporté, contesté ou hypothèse |
| Document d’archive ou véritable pièce | Source authentique et autorisée, montrée sans retouche qui change son sens; annotations éditoriales clairement séparées |
| Générique et transitions | Identité originale de l’émission, collage animé discret, musique originale |

Le montage peut alterner plateau photoréaliste, lieux, reconstitutions et explications en collage. Prévois des transitions lisibles et stables; ne donne jamais l’apparence d’une vraie archive à une illustration générée.

## Direction visuelle originale

Pour les scènes explicatives en collage, utiliser une matière papier découpé : papiers déchirés, textures d’imprimerie, trames demi-teintes, bandes adhésives, tampons graphiques, ombres légères et mouvements image par image. Palette suggérée : ivoire et kraft désaturés, noir d’encre, gris imprimé, avec un accent rouge maîtrisé et une touche ocre si utile. Adapter au sujet et à la lisibilité; ne pas reproduire un générique, un logo, une mise en page, une typographie distinctive ou une musique d’une émission ou d’une marque existante.

Les labels générés dans les images sont souvent imprécis : ne demande pas au modèle d’écrire des noms, dates, numéros de dossier ou verdicts. Génère la composition sans texte, puis ajoute au montage les titres relus et exacts, leurs sources et leur statut. Tout document fictif d’illustration doit être visiblement abstrait ou porter une mention comme « illustration graphique — document non authentique ».

## Préparation audio et découpage synchronisé

1. Verrouille le texte de narration après validation éditoriale.
2. Enregistre ou génère la narration une seule fois avec une voix autorisée; relève la durée réelle et, si possible, les repères de début et fin des phrases ou des mots.
3. Découpe l’audio en unités sémantiques : chaque unité soutient une idée et correspond à un visuel. Pour VideoExpress, viser environ 3 à 10 secondes lorsque les commandes le permettent; le réglage de référence de la série reste 8 secondes si l’utilisateur n’a pas choisi autre chose. Ne force pas une scène de 8 secondes si l’idée dite ne s’y prête pas.
4. Inscris pour chaque unité le timecode, les mots réellement prononcés, le sujet visuel, le statut factuel et la source de travail.
5. Fais apparaître l’information visuelle au moment où la narration la présente. Évite une carte ou un portrait d’une autre personne qui resterait à l’écran sur la phrase en cours.
6. Après assemblage, vérifie les coupes, l’ordre des unités et la couverture de la narration. N’accélère pas, ne coupe pas ou ne réécris pas un passage pour sauver une synchronisation ratée; réajuste le découpage visuel.

Si la durée des clips disponibles ne permet pas une synchronisation propre, adapte le découpage avant génération. Ne prétends pas avoir vérifié des mots à la frame près si l’audio ou la timeline ne permet pas ce contrôle.

## Motifs graphiques pour l’analyse

- **Chronologie** : une ligne de temps animée, chaque date reliée à une source ou à la mention « date rapportée par… ».
- **Carte** : lieux confirmés, échelle et sens de déplacement connus; distingue trajet attesté et trajet hypothétique.
- **Fiche indice** : nom descriptif neutre, provenance, constat, portée, limite et éventuelle contestation.
- **Tableau des versions** : deux récits ou positions côte à côte, attribués, sans fabriquer de symétrie si les preuves ne sont pas équivalentes.
- **Schéma des liens** : flèches pleines uniquement pour les relations établies par les sources; pointillés ou autre code accompagné de « piste/hypothèse » pour le reste.
- **Carton judiciaire** : juridiction, date, décision et statut à jour; ne transforme pas le langage juridique en raccourci sensationnaliste.

Ces graphiques synthétisent l’information; ils ne créent pas de preuve nouvelle. Aucun visage, nom ou détail ne doit relier visuellement une personne à une infraction au-delà de ce que la source et le statut judiciaire autorisent.

## Fiche de planification d’un beat visuel

Pour chaque beat de collage, préparer :

- Séquence et numéro de scène.
- Timecode ou durée visée.
- Phrase exacte de narration.
- Fonction : chronologie / carte / indice / comparaison / transition.
- Statut factuel et référence de source.
- Composition sans texte intégré (élément principal, éléments secondaires, espace disponible pour les cartons).
- Mouvement en deux ou trois étapes continues : état initial, évolution, état final.
- Libellé à poser au montage, avec orthographe et ponctuation exactes.
- Mention « illustration/reconstitution » si nécessaire.
- Vérification de continuité avec le beat précédent et suivant.

### Gabarit de prompt visuel

**Image — English prompt (for a generated explanatory collage):**

“Editorial paper-cut collage infographic for a serious French true-crime investigation documentary; [one verifiable concept only]. Layered torn archival-style paper textures, restrained halftone print, matte ink, subtle paper fibers and soft cutout shadows. Muted ivory, kraft, charcoal and grey, with one controlled red accent. Clear central composition with uncluttered negative space reserved for editor-added labels. No readable text, no logos, no fabricated evidence, no photorealistic portrait of a private person, no implication of guilt. 16:9 landscape.”

Remplace le ratio uniquement par celui validé. Décris l’idée visuelle concrète; ne demande jamais au générateur de simuler une pièce authentique.

**Video — English prompt:**

“Animate the same paper-collage composition as one continuous explanatory beat. Preserve the exact layout, palette, paper layers and unlabeled reserved areas. [Describe one modest motion that explains the verified idea.] Use a restrained overhead camera move or gentle push-in, with two or three connected shot changes only when the clip duration allows. No new facts, no invented text, no new faces, no implied suspect identification. End on a clean settled composition suitable for the next edit. No generated speech.”

Les prompts sont des exemples à personnaliser à partir du dossier vérifié. Les cartons et leurs sources sont ajoutés au montage, pas inventés par le générateur.

## Assemblage et contrôle qualité

- Garde la voix du présentateur audible; la narration domine les scènes explicatives.
- Place une seule image ou un seul clip par beat narratif; assemble dans l’ordre réel du récit.
- Les détails d’une véritable preuve restent inchangés. Pour la rendre lisible, utilise un encadré séparé, un agrandissement fidèle ou une transcription vérifiée clairement distinguée de l’original.
- Vérifie que le carton correspond à la source, que le code visuel des statuts reste constant et que chaque transition ne suggère pas une causalité non démontrée.
- Évite les textes illisibles générés, les effets de montage qui ajoutent un sens accusatoire et la musique qui transforme une hypothèse en révélation.
- Termine le programme par une conclusion journalistique claire et le statut judiciaire daté selon le prompt maître.

## Mode d’emploi combiné

1. Utiliser d’abord **PROMPT_MAITRE.md** pour établir sources, chronologie, angle, structure d’émission, reconstitutions et conclusion.
2. Ajouter ce module aux consignes de production lorsqu’on prépare le découpage visuel.
3. Appliquer le collage animé aux explications, chronologies, cartes et transitions; conserver les scènes du présentateur et les reconstitutions dans leur traitement documentaire approprié.
4. Produire les cartons avec le montage et vérifier chaque date, nom, source et statut.

Référence de méthode : [VOX-Style Documentary Video Workflow](https://github.com/ai-playbooks/vox-style-documentary). Cette variante est rédigée pour le true crime et n’en copie pas les assets, le texte ni une identité de marque.
