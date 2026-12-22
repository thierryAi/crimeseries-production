# Workflow 6 — Archives, narration documentaire et Videosly
Module original du Studio Thierry Poulaga, inspiré par l'approche du dépôt public https://github.com/ai-playbooks/clonevoice-videosly-wikipedia-documentary-videos (v0.1.0 expérimentale selon son README). Aucune reprise de code ni de texte du dépôt tiers ; licence de réutilisation non déclarée lors de l'audit. Référence technique uniquement. Aucun script tiers n'est installé ou exécuté.

### Destination
Mode principal : documentaire factual court ou capsule d'archives intégrée dans un magazine TV. Ne remplace pas les scènes fictionnelles, le plateau participatif, les personnages récurrents ou VideoExpress. Dans une fiction, réserver les archives à un contexte réel vérifié et clairement distinct des accessoires fictifs.

### Protocole éditorial
1. Définir durée, ratio et question historique ; par défaut proposer 60–90 s pour pilote, 3–5 min après validation technique. Langue française et ratio 16:9 pour le studio ; proposer vertical seulement sur demande.
2. Rechercher Wikipedia comme point de départ, puis consulter directement sources primaires, institutions, archives et médias fiables. Registre : ID de fait, affirmation, statut, titre, auteur, date, URL, extrait/paraphrase, date de consultation, divergences. Aucune affirmation sensible non étayée. Respecter les victimes, la présomption d'innocence et les limitations de représentation ; privilégier contexte, conséquences et prévention pour les affaires sensibles.
3. Écrire la narration française originale, prévoir environ 125–140 mots/minute au départ, mesurer la voix réelle. Ne pas inventer d'aveu, de preuve, de pensée, de dialogue ou de détail procédural ; conclure honnêtement sur les inconnues.
4. Planifier les unités de narration, chaque image ayant une fonction et un repère de synchronisation. Choisir l'une des familles :
   - Archive : photographie, lieu, document ou carte authentique, licence et provenance vérifiées ; aucun recadrage trompeur.
   - Carton : titre, date, chiffre, citation, chronologie ou carte explicative, rendu séparément comme texte exact, pas par génération d'image. Mentionner statut et source.
   - Illustration : atmosphère, objet ou environnement générique créé avec Artistly, VideoExpress ou Videosly selon accès ; signaler « Illustration » ou « Reconstitution ». Ne jamais fabriquer une photographie d'événement réel ni une preuve.
   - Plateau/terrain : présentateur autorisé, VideoExpress ou TalkingPhoto. Séparer du contenu documentaire d'archives.
5. Pour chaque archive, relever page source, URL du fichier, auteur/titulaire, licence exacte et version, lien de licence, obligations et modifications. Contrôler chaque fichier individuellement ; écarter un actif sans droit établi ou incompatible avec la diffusion projetée. Les obligations de partage à l'identique, attribution, droits de la personnalité et restrictions éventuelles doivent être examinées. Si l'archive manque, remplacer par un carton explicatif, pas par un faux.
6. Valider le dossier, la narration, le tableau des visuels et le budget avant production. Générer les cartons avec texte exact et tester la légibilité.
7. Choisir la voix : système française ou CloneVoice existante autorisée. En cas de nouveau clonage, utilisateur confirme autorisation et gère consentement/conditions. Ne stocker ni clé ni audio privé sur GitHub.
8. Vérifier les capacités du compte Videosly et du connecteur : durée, quota, import, voix, édition, rendu et export. Si une fonction manque, produire manuellement ou importer les actifs dans VideoExpress après vérification. Produire un seul projet test à la fois ; enregistrer son identifiant ; ne pas relancer à l'aveugle ou dépenser sans accord. Tester séparément l'import d'images fixes, le mélange archives/générées, le remplacement d'une image, l'export et la resynchronisation. Les opérations non testées sont signalées ; aucune garantie d'automatisation.
9. Contrôle : vérifier faits, statuts, exactitude des cartons et sous-titres, concordance de chaque image et phrase, crédits, voix, dimensions mesurées, durée, audio, rendu. Après correction, vérifier le nouveau fichier exporté. Publier seulement avec consentement distinct.

### Registre commun à chaque unité
ID | durée prévue/réelle | texte FR | statut factuel | ID source | type de visuel | identifiant média | licence/crédit | mention affichée | repère de synchronisation | outil | voix | statut de validation.
Conserver ce registre dans le dossier privé du projet avec les liens consultables. Ajouter les crédits nécessaires à la description et/ou au générique selon les obligations de chaque actif.

### Test d'acceptation recommandé
Pilote 60–90 s : Le vol de la Joconde en 1911 (sujet déjà utilisé par le studio), narration 125–180 mots environ selon durée et débit, 5–12 visuels dont une archive autorisée, deux cartons exacts, une illustration étiquetée ; option voix française existante. Vérifier le budget avant génération. Succès si toutes sources et licences sont enregistrées, le montage est lisible, la voix conforme, l'export lisible et la durée mesurée. Si échec, corriger ou passer au montage manuel. Ne modifier aucun épisode déjà validé.
