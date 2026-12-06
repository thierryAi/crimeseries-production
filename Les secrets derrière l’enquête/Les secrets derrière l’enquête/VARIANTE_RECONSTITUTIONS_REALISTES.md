# Variante — Reconstitutions réalistes

Ce module adapte les outils de mise en scène, de bible de personnages et de découpage du [Realistic Mini Dramas Workflow](https://github.com/ai-playbooks/realistic-mini-dramas) aux reconstitutions de l’émission **Les secrets derrière l’enquête**. Il complète **PROMPT_MAITRE.md** et **VARIANTE_VOX_TRUE_CRIME.md** sans les remplacer. Le cadre journalistique de l’émission reste prioritaire.

## Usage dans l’émission

Cette méthode sert à réaliser des scènes courtes de reconstitution photoréaliste intégrées à un documentaire plus long. Elle ne transforme pas le programme en fiction verticale et ne modifie pas sa durée principale. Un teaser vertical peut être conçu séparément si l’utilisateur le demande.

| Élément | Traitement |
|---|---|
| Présentateur | Vidéo photoréaliste et continuité stricte de son identité, de sa voix et de sa tenue |
| Fait reconstitué et documenté | Mise en scène sobre des gestes strictement soutenus par les sources, avec carton « Reconstitution » |
| Détails inconnus | Ne pas les inventer; cadrer sur un lieu ou un objet, ou utiliser une silhouette non identifiable avec une mention des limites |
| Échange ou dialogue non conservé | Ne pas le recréer comme citation; préférer la narration indirecte ou le silence |
| Preuve authentique | Garder le document ou l’objet réel séparé de toute illustration et ne pas le modifier |
| Explication graphique | Utiliser le collage explicatif de VARIANTE_VOX_TRUE_CRIME.md pour les cartes, chronologies et liens d’indices |

## Règles dramatiques adaptées au réel

La progression dramatique suit l’ordre documenté de l’enquête : découverte, constatations, pistes, vérifications et décisions. Un fait établi peut servir d’ouverture à froid si son contexte est respecté. N’invente jamais une menace, un aveu, une révélation, un rebondissement ou un retournement pour créer un twist. Ne présente pas une piste comme une découverte si elle est seulement hypothétique.

Une scène = une action visuelle et une information précise. Privilégie le geste, le décor, un objet attesté ou le regard du présentateur; évite les actions simultanées confuses. Les lignes de dialogue ne sont utilisées que si elles sont des citations vérifiées et leur attribution est claire. Dans les autres cas, le narrateur rapporte l’événement au discours indirect. Les paroles exactes inconnues restent inconnues.

Les sons dramatiques créés (porte, pas, ambiance) ne doivent pas être présentés comme des enregistrements réels. N’ajoute pas de cris, détonations ou détails de violence pour intensifier le récit. Pas de ralenti ou de silence artificiel qui induirait une interprétation factuelle.

## Bible de personnages et de lieux

Avant les scènes, consigne séparément :

- Le présentateur : référence photo approuvée, description fixe, tenue, voix et posture.
- Personnes réelles : statut procédural exact et sources visuelles autorisées. N’invente pas de portrait ressemblant d’une personne privée. Si aucun visuel fiable et autorisé n’est disponible, ne montre pas de visage identifiable.
- Rôles non identifiés : description neutre (silhouette, mains, cadrage de dos), sans signe visuel qui désignerait arbitrairement un suspect.
- Chaque lieu : éléments attestés, époque, météo si connue, architecture, éclairage, objets vérifiés et détails non établis à exclure.
- Continuité : mêmes habits et accessoires d’une séquence continue, géographie stable, même apparence et même palette. Ne change pas de référence en cours de projet sans l’accord de l’utilisateur.

## Rythme et durée

Conserve la durée globale et le format choisis pour l’épisode. Pour les reconstitutions, découpe le texte en unités visuelles brèves, généralement 4 à 8 secondes selon l’action et l’outil; garder 8 secondes comme valeur par défaut si l’utilisateur le souhaite ou si elle correspond au réglage du projet. Les clips plus longs sont permis lorsqu’une action documentée a besoin d’espace. Ne raccourcis pas un passage journalistique au point d’effacer une attribution, une réserve ou une précision judiciaire.

Une scène commence sur un mouvement naturel déjà en cours uniquement si cela ne change pas l’ordre réel des faits. Les changements de cadre doivent servir la compréhension : plan général du lieu, détail de l’objet documenté, plan de geste établi, retour présentateur. La fin de scène ne doit pas fabriquer de suspense ou de menace.

## Gabarit de scène de reconstitution

**SCÈNE [N°] — Reconstitution illustrative — [durée]**

- Fait rapporté : [formulation sourcée et catégorie factuelle]
- Source et limites : [référence; éléments connus et inconnus]
- Personnes visibles : [statut, degré d’identification autorisé]
- Lieu et époque : [description vérifiée]
- Action unique : [geste attesté, sans détail ajouté]
- Dialogue : [citation vérifiée avec attribution, sinon « aucun dialogue reconstitué »]
- Carton prévu au montage : « Reconstitution illustrative » et, si utile, « détails exacts non documentés »
- Prompt image (anglais si utile) : cadrage, décor documenté, composition, apparence autorisée, lumière sobre, aucun texte ajouté dans l’image
- Prompt vidéo (anglais si utile) : mouvement caméra et action limitée, continuité stricte, aucun nouveau geste ni personnage
- Narration (français) : [texte qui distingue fait, déclaration et hypothèse]
- Raccord : [lien avec scène précédente/suivante]

### Exemple de gabarit visuel

**Image — English prompt:**

“Photorealistic documentary reconstruction, not archival footage. [Verified location and period details only.] A non-identifiable figure seen from behind performs only this documented action: [action]. Neutral restrained lighting, natural camera perspective, no readable text, no logos, no invented evidence, no visible face, no implied guilt. Compose for [validated aspect ratio].”

**Video — English prompt:**

“Continue the same restrained documentary reconstruction and preserve the exact wardrobe, location, props and lighting. Show only [the documented action], with natural movement and a steady, restrained camera. Do not add dialogue, gestures, people, evidence or events. No generated speech, no music, no violence. End on a neutral frame for the narrator’s next explanation.”

Adapte ou retire les éléments entre crochets selon les sources. Ce gabarit ne justifie jamais d’inventer un détail visuel.

## Montage et vérification

- Distingue la scène de reconstitution par un carton éditorial lisible; ne laisse pas croire qu’il s’agit d’archives.
- Coupe les temps morts uniquement si cela ne retire ni mot prononcé ni contexte utile. Garde des pauses naturelles quand elles aident à comprendre.
- Assemble les clips dans l’ordre exact du récit validé; vérifie les raccords de vêtements, objets, lieux et direction de regard.
- Contrôle que chaque scène correspond à une source et ne va pas plus loin que celle-ci.
- Si une image générée contredit le dossier (visage, arme, objet, geste, architecture ou heure), écarte-la et corrige le prompt au lieu de l’intégrer.
- Vérifie que le son ajouté est une ambiance illustrative et que le mix ne le fait pas passer pour une preuve sonore.
- Laisse les animations de collage aux schémas explicatifs; ne les mélange pas à la reconstitution photoréaliste dans le même plan si cela brouille le statut de l’image.

## Mode d’emploi à trois méthodes

1. **PROMPT_MAITRE.md** établit les faits, sources, structure d’émission, limites et conclusion.
2. **VARIANTE_RECONSTITUTIONS_REALISTES.md** conçoit les reconstitutions réalistes et la continuité des personnages/lieux.
3. **VARIANTE_VOX_TRUE_CRIME.md** met en images les chronologies, cartes, indices et explications graphiques en collage.

Une affaire peut utiliser une, deux ou trois méthodes selon les besoins. Elles se combinent dans l’émission, mais gardent des fonctions visuelles distinctes. Référence méthodologique : [Realistic Mini Dramas Workflow](https://github.com/ai-playbooks/realistic-mini-dramas). Cette adaptation n’en reprend ni les personnages, ni les scripts, ni les consignes conçues pour la fiction courte verticale.
