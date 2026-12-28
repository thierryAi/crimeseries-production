# CrimeSeries Production 6.0 — YouTube Automation (proposition)

Une extension additive : aucun remplacement des workflows 4.1/5.0. Aucun outil tiers installé, aucune API active. Lire [audit](AUDIT.md) et [workflow](WORKFLOW.md).

## Démarrer
- Codex : ouvrir le dépôt sur la branche 6.0, demander "$crimeseries-youtube — prépare un documentaire de 5 minutes, budget 0 €". Le skill de projet se trouve dans .agents/skills ; il n'est pas installé dans un compte ChatGPT personnel.
- ChatGPT : joindre ou ouvrir WORKFLOW.md, PROMPT_MAITRE_STUDIO.md et playbooks indiqués ; donner le même brief en langage naturel. Si la surface prend en charge les Skills, une installation séparée pourra être étudiée, après revue. Aucun abonnement requis par ce dépôt, mais les capacités et quotas ChatGPT varient.
- Production : générer manuellement les plans dans les outils habituels si les intégrations ne sont pas disponibles ; ne pas lancer de service payant.
- Montage : exporter les clips approuvés avec leurs pistes sonores, les placer avec le manifeste dans un dossier privé hors dépôt, puis utiliser Python 3.10+ et FFmpeg/ffprobe locaux.

## Montage local
Copier manifest.example.json dans le dossier privé sous le nom manifest.json, remplacer les scènes d'exemple par les plans réellement approuvés. L'ordre est celui du tableau JSON. Les chemins doivent être relatifs au dossier du manifeste. Tous les MP4 doivent avoir une piste audio (même silencieuse, si intentionnel). Pas de retiming ni de doublage automatique. Le programme réencode en 1920×1080, 30 fps, H.264/AAC en préservant le ratio (bandes si nécessaire) et conserve les clips source. Le montage est une coupe simple ; transitions, habillage, mixage, cartons et sous-titres nécessitent une préparation préalable ou une étape séparée.

Depuis le dépôt :
```bash
python3 automation/assemble.py /chemin/prive/manifest.json
python3 automation/assemble.py /chemin/prive/manifest.json --render
```
Le premier appel vérifie les fichiers et imprime un plan sans écrire. Le second crée un dossier neuf nommé export-6 (refus si déjà présent), master.mp4 et montage.json (mesures techniques et repères de début de scène calculés à partir des segments encodés). Ne pas considérer les repères comme des chapitres YouTube validés sans les vérifier sur le master. Aucun envoi réseau, aucune musique ajoutée, aucune installation. Si erreur, inspecter le dossier partiel avant toute nouvelle tentative ; ne supprimer que les fichiers générés après confirmation.

## Limites
La recherche, l'écriture et le dossier de fabrication sont orchestrés par le modèle, pas par un service autonome permanent. Les fonctionnalités/quotas Artistly, CloneVoice, TalkingPhoto, VideoExpress et Videosly ne sont pas testés ici. Remotion est facultatif et non installé. Aucun rendu depuis un simple titre sans médias. Le script ne valide pas les faits, la propriété intellectuelle, le cadrage, le contenu de l'audio ou le consentement : revue humaine obligatoire.
