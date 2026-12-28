# CrimeSeries Production — Studio Thierry Poulaga

Playbooks francophones pour produire avec VideoExpress et l’inspecteur Thierry Poulaga.

## Choisir un mode

- **Fiction policière :** utiliser [PLAYBOOK.md](PLAYBOOK.md) pour les séries policières fictives et leur continuité narrative.
- **Émission télévisée d’enquête :** utiliser [PLAYBOOK_EMISSION_TV.md](PLAYBOOK_EMISSION_TV.md) pour alterner plateau, voix off, indices et reconstitutions, avec des règles dédiées aux affaires réelles.

## Utilisation

1. Ouvrir le playbook correspondant au projet.
2. Dans une nouvelle conversation, fournir le lien Raw du playbook choisi ou joindre le fichier.
3. Joindre les photos autorisées et le synopsis ou les documents nécessaires dans la conversation, pas dans le dépôt public.
4. Pour une affaire réelle, vérifier les sources et distinguer faits établis, témoignages, accusations, hypothèses et décisions judiciaires.
5. Vérifier les réglages disponibles dans VideoExpress. Si le navigateur n’est pas accessible, utiliser les prompts et instructions en mode manuel.

Le dépôt conserve les deux variantes : le playbook d’origine reste consacré à la fiction; la nouvelle version apporte un format d’émission documentaire. Ne placer dans GitHub ni photos privées, ni identifiants, ni secrets.

Les coûts de génération dépendent du compte et de VideoExpress. Autoriser les dépenses seulement dans les limites choisies pour le projet.

## Entrée commune Studio Thierry Poulaga — proposition 5.0
Pour un nouveau projet multi-outils, commencer par [PROMPT_MAITRE_STUDIO.md](PROMPT_MAITRE_STUDIO.md). Les playbooks historiques ci-dessus restent les références spécialisées. Le module [Dialogue et voix](WORKFLOWS/DIALOGUE_VOICE.md) fixe la continuité sonore ; le module [Archives documentaire](WORKFLOWS/ARCHIVES_DOCUMENTAIRE.md) ajoute la recherche, les cartons et la production de capsules avec Videosly. La disponibilité des logiciels et le budget sont vérifiés avant génération.

## Proposition 6.0 — automatisation YouTube (brouillon)
Pour démarrer : [Guide 6.0](automation/README.md), [workflow maître](automation/WORKFLOW.md), [audit des outils](automation/AUDIT.md). Les six méthodes 5.0 restent intactes. Le mode gratuit prépare et assemble les médias locaux validés, sans API payante et sans publication automatique. Dans Codex, demander `$crimeseries-youtube` ; dans ChatGPT, fournir le workflow et le prompt maître Studio.
