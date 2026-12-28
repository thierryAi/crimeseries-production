# Validation de la proposition 6.0

Test exécuté le 28/12/2026 avec Python 3.12.16 et FFmpeg 7.1.6, sans téléchargement ni API : deux clips synthétiques 320×240, 1 s, 25 fps, couleur unie et silence AAC.
- Compilation Python : OK.
- Plan : 2 s estimées, aucun dossier export créé.
- Rendu : master MP4 1920×1080 H.264/AAC, durée mesurée 2,021 s ; décodage intégral sans erreur.
- Repères de scènes : 0 et 1 s (durées des segments).
- Deuxième rendu dans un dossier existant : refus (pas d'écrasement).
- Retrait d'approbation d'une scène : refus.
Ces tests ne valident pas les sources éditoriales, les clips réels, la lisibilité ou le mixage, ni les services externes. Le pilote réel reste à effectuer après revue de la PR. Le test ne consomme aucun crédit.
