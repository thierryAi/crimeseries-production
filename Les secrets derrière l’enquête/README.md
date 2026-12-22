# Les secrets derrière l’enquête

Variante complète d’émission criminelle inspirée de [Historical Documentary Video Workflow](https://github.com/ai-playbooks/historical-documentary-video-workflow), réorientée vers le true crime documentaire et l’investigation journalistique.

## Objectif

Concevoir un épisode immersif avec présentateur, générique original, narration, chronologie, enquête, reconstitutions réalistes clairement signalées, analyse des preuves et conclusion. Le suspense repose sur les faits vérifiés et les questions réellement ouvertes.

## Fichiers

- [PROMPT_MAITRE.md](PROMPT_MAITRE.md) — consignes détaillées pour concevoir et produire un épisode.
- [README.md](README.md) — guide de prise en main.

## Utilisation

1. Fournir le prompt maître à l’agent de production.
2. Indiquer l’affaire, les sources et les paramètres connus.
3. Vérifier le dossier factuel, les sources, la chronologie, l’angle et le plan avant les scènes.
4. Produire par séquences et vérifier la continuité ainsi que les mentions des reconstitutions.

## Principes éditoriaux

- Distinguer faits établis, déclarations, accusations, hypothèses, éléments contestés et décisions de justice.
- Ne pas inventer de preuves, dialogues, aveux, mobiles ou détails médico-légaux.
- Attribuer les affirmations importantes à des sources consultables et signaler les incertitudes.
- Respecter les victimes, les proches et la présomption d’innocence; éviter les détails graphiques gratuits.
- Identifier clairement toute reconstitution ou illustration générée.

Ce playbook guide une production assistée par IA. Les sources et le montage doivent être vérifiés avant publication.


## Deux méthodes qui se complètent

Ce dossier combine deux approches dans un même épisode. Le prompt maître fixe le traitement journalistique de l’affaire : sources, chronologie, enquête, reconstitutions et statut judiciaire. Le module visuel adapte au true crime le collage animé explicatif de [VOX-Style Documentary Video Workflow](https://github.com/ai-playbooks/vox-style-documentary).

Par défaut, le présentateur et les reconstitutions gardent une apparence documentaire photoréaliste; le collage papier sert aux cartes, chronologies, transitions et analyses graphiques. Les preuves et archives authentiques restent distinctes des illustrations.

### Fichiers du workflow combiné

- [PROMPT_MAITRE.md](PROMPT_MAITRE.md) — cadre éditorial et production complète de l’émission.
- [VARIANTE_VOX_TRUE_CRIME.md](VARIANTE_VOX_TRUE_CRIME.md) — adaptation visuelle du collage animé, synchronisation et gabarits de scènes explicatives.
- [README.md](README.md) — guide de prise en main.


Une troisième méthode complète le dossier : les reconstitutions photoréalistes, adaptées du workflow Realistic Mini Dramas. Elles servent uniquement à illustrer des faits documentés, avec continuité des personnages et lieux; elles ne créent ni dialogues, ni rebondissements, ni culpabilité. Le format principal reste l’émission longue; le vertical est réservé à un teaser si demandé.

### Les trois méthodes

1. **PROMPT_MAITRE.md** — rigueur journalistique et structure de l’émission.
2. **VARIANTE_RECONSTITUTIONS_REALISTES.md** — scènes de reconstitution photoréalistes et continuité.
3. **VARIANTE_VOX_TRUE_CRIME.md** — collage animé pour chronologies, cartes et analyses visuelles.

Les méthodes se combinent selon l’épisode, chacune gardant sa fonction visuelle. Référence : [Realistic Mini Dramas Workflow](https://github.com/ai-playbooks/realistic-mini-dramas).

## Mise à jour de navigation — architecture studio 5.0
La section historique « trois méthodes » décrit l'ancienne configuration. Le socle actuel comprend quatre méthodes : Historical Documentary, Vox Style, Realistic Mini Dramas ([fichier situé dans le sous-dossier](Les%20secrets%20derri%C3%A8re%20l%E2%80%99enqu%C3%AAte/VARIANTE_RECONSTITUTIONS_REALISTES.md)) et [Realistic Consistent Character](CONSISTENT_CHARACTER.md). Les modules optionnels complémentaires sont [Dialogue et voix](../WORKFLOWS/DIALOGUE_VOICE.md) et [Archives documentaire](../WORKFLOWS/ARCHIVES_DOCUMENTAIRE.md). Point d'entrée commun : [PROMPT_MAITRE_STUDIO.md](../PROMPT_MAITRE_STUDIO.md). Les fichiers, scènes et validations historiques sont conservés.
