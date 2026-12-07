# 🌌 DarkMatterK3@Home — Comprendre le projet en termes simples

> **Version grand public & médiation scientifique** · Mis à jour : décembre 2026  
> **Lire en ligne (version illustrée) :** [https://darkmatter.socrate-ai-lab.com/vulgarisation.html](https://darkmatter.socrate-ai-lab.com/vulgarisation.html)  
> **Dépôt principal :** [DarkMatterK3-Home.github.io](https://github.com/xaviercallens/DarkMatterK3-Home.github.io)

---

## En bref : de quoi parle ce projet ?

Tout ce que nous voyons dans le ciel — étoiles, planètes, gaz, galaxies — ne représente qu'environ **5 %** du contenu énergétique de l'Univers. Les **95 %** restants se partagent entre deux grandes énigmes de la physique contemporaine :
- la **matière noire** (~27 %), qui agit comme une colle gravitationnelle maintenant la cohésion des galaxies et des filaments cosmiques ;
- l'**énergie noire** (~68 %), associée à l'expansion accélérée de l'Univers.

**DarkMatterK3@Home** est le volet expérimental d'un programme de recherche ouverte (**SocrateAI**) qui explore une **hypothèse géométrique** : et si certaines propriétés attribuées au secteur sombre pouvaient être éclairées par des structures mathématiques très particulières appelées **surfaces K3** ?

> **⚠️ Encadré d'honnêteté scientifique (à lire en priorité)**  
> Ce projet distingue strictement **ce qui est prouvé en mathématiques** de **ce qui reste une hypothèse en physique**.  
> - **Mathématiques (établi) :** plusieurs propriétés arithmétiques et géométriques des surfaces K3 étudiées sont vérifiées mécaniquement par ordinateur (assistant de preuve **Lean 4** et certificats symboliques).  
> - **Physique (non démontré) :** **aucune découverte de matière noire ni d'énergie noire n'est revendiquée à ce jour.** Le pont théorique permettant de déduire une prédiction cosmologique chiffrée directement depuis ces surfaces K3 est aujourd'hui bloqué sur trois obstacles mathématiques documentés (branche de falsification **F5b**).

---

## 1. L'analogie de l'origami cosmique : qu'est-ce qu'une surface K3 ?

Pour imaginer l'idée sans équations, prenons une feuille de papier :
- Un **plan** est plat et sans courbure.
- Une **sphère** ou un **tore** (une bouée) sont des surfaces fermées simples.
- Une **surface K3** est l'équivalent en géométrie complexe d'un **origami de haute précision** : une forme fermée, parfaitement équilibrée (dite de *Calabi-Yau*), dotée de symétries internes remarquables.

En physique théorique (notamment en théorie des cordes et en *théorie F*), certains chercheurs étudient des univers comportant des **dimensions supplémentaires microscopiques**, enroulées sur elles-mêmes à une échelle infiniment plus petite qu'un atome — un peu comme un câble électrique vu de loin ressemble à une ligne à 1 dimension, mais révèle une section circulaire dès qu'on s'en approche.

### L'hypothèse « double échelle » (*Dual-Scale*)
Notre programme formule la **conjecture** suivante (statut **Tier C**, spéculatif et non établi) :
1. **À grande échelle**, la géométrie d'une surface **K3** sélectionnée parmi des familles arithmétiques bien identifiées (les suites sporadiques de Cooper, dont `s₇` → surface **X₃** et `s₁₀` → surface **X₄**) servirait de cadre au vide cosmologique.
2. **À l'échelle des galaxies**, des courbes elliptiques associées à cette géométrie décriraient une physique locale susceptible d'influencer la répartition de la matière.

**Attention :** posséder une belle relation mathématique entre une surface K3 et une courbe elliptique (ce que nous savons prouver formellement) **ne suffit pas** à prouver qu'un couplage physique existe dans la nature. Pour qu'une idée devienne un modèle physique testable, il faut dériver une prédiction chiffrée qui diffère du modèle cosmologique standard ($\Lambda$CDM), puis la confronter à de vraies observations astronomiques — en acceptant à l'avance qu'elle puisse être réfutée.

---

## 2. Comment le projet est organisé : trois volets complémentaires

Le programme est découpé en **trois chantiers indépendants** (*Streams*) qui se contrôlent mutuellement :

| Volet | Dépôt | Rôle en termes simples |
| :--- | :--- | :--- |
| **Stream 1 — Théorie formelle** | `SocrateAI-DualScaleTopologicalUniverseModel-LeanProposal` | Traduire les théorèmes mathématiques en code vérifié par le noyau logique **Lean 4**, afin qu'aucune erreur de calcul ou étape « sautée » ne passe inaperçue. |
| **Stream 2 — Sélection géométrique** | `SocrateAI-Scientific-Agora-K3-DarkMatter` | Tester et classer les surfaces K3 candidates selon des critères rigoureux gelés à l'avance (`K3_CRITERIA.md`), sans pouvoir « tricher » en adaptant les règles après coup. |
| **Stream 3 — Expérimentation** | `DarkMatterK3-Home.github.io` *(ce dépôt)* | Construire les outils de calcul, calibrer les algorithmes sur des modèles exacts, recenser les contraintes observationnelles publiques (SDSS, DESI, Euclid, Lyman-$\alpha$) et préparer des tests falsifiables. |

---

## 3. L'échelle de vérité en 3 niveaux (Tier A / B / C)

Pour éviter toute confusion entre un théorème de mathématiques, un test logiciel et une découverte d'astrophysique, chaque affirmation du projet porte un **niveau de preuve explicite** :

### 🟢 Tier A — Mathématiques établies & certifiées par ordinateur
Ce sont des résultats solides, vérifiables indépendamment par n'importe qui :
- Les identités d'opérateurs différentiels (symétrique-carré $L_3 = \mathrm{Sym}^2(L_2)$) pour les familles de Cooper `s₇` et `s₁₀` sont **prouvées formellement en Lean 4** (zéro `sorry`, zéro axiome caché).
- L'identification des surfaces K3 singulières **X₃** (pour `s₇`) et **X₄** (pour `s₁₀`) et de leurs réseaux de Shioda–Inose repose sur des certificats symboliques exacts.
- Les tests de calibration numérique sur un modèle de physique quantique exactement soluble (la chaîne d'Aubry–André) passent avec une précision meilleure que $10^{-11}$, tandis que les **contrôles négatifs** (potentiels aléatoires) échouent bien comme exigé.

### 🟡 Tier B — Vérifiable, en cours de certification ou d'audit
Ce sont des propriétés mathématiques ou méthodologiques qui peuvent être tranchées par le calcul :
- Critères de sélection géométrique (`K3_CRITERIA.md`) et extensions vers de nouvelles pistes de compactification.
- Recensement systématique de la littérature sur la **matière noire floue mixte** (composante ultra-légère minoritaire $f < 1$ sondée par la forêt Lyman-$\alpha$) : notre audit Phase 0 (`WP-E6 v2`) montre que **152 à 182 cellules** de l'espace masse/fraction restent ouvertes dans la fenêtre étudiée, et nos tests synthétiques sur grille complète (56 cellules) ont validé la règle de reproductibilité de l'optimiseur (`E-B+R`).

### 🔴 Tier C — Conjectures physiques (non démontrées)
C'est la frontière exploratoire — **aucun résultat n'y est acquis** :
- Le lien entre les surfaces K3 étudiées et la matière noire ou l'énergie noire réelle de notre Univers reste une **hypothèse spéculative**.
- La tentative de construire un pont physique direct (flux/tadpole, lot `S3-00b`) s'est heurtée à **trois blocages indépendants**, déclenchant comme prévu notre protocole d'arrêt (**branche F5b**, détaillée dans [`NO_PREDICTION_BRANCH.md`](NO_PREDICTION_BRANCH.md)).
- Tant qu'aucune prédiction quantitative n'est figée (*pinned*) dans git avant l'ouverture des données, **aucune comparaison sur données réelles n'est autorisée à revendiquer un test physique**.

---

## 4. Pourquoi nos garde-fous et nos erreurs publiées comptent autant que nos succès

En science ouverte, la crédibilité ne vient pas de promesses spectaculaires, mais de la **capacité à détecter et publier ses propres erreurs**. Au fil du projet, nous avons mis en place des règles strictes — y compris automatisées dans l'intégration continue (CI) :

1. **Séparation stricte simulation vs observations réelles :** nos premiers prototypes GPU (Tesla T4, 50 millions de galaxies simulées en moins d'une seconde de FFT 3D) ont démontré l'efficacité *informatique* du pipeline, mais pas un résultat *physique*. Nos documents de validation initiaux ont été recadrés en **Preuves de Concept logicielles** et protégés par un garde-fou automatisé ([`tools/scientific_guardrail.py`](tools/scientific_guardrail.py)).
2. **Divulgation publique des erreurs (`F6`) :** lorsqu'une vérification automatique a détecté deux erreurs algébriques dans une annexe (`PREDICTION_APPENDIX_A.md`), nous les avons documentées publiquement dans [`README.md`](README.md) et [`DERIVATION_DISPUTES.md`](DERIVATION_DISPUTES.md) au lieu de les corriger silencieusement.
3. **Interdiction du « réglage après coup » :** toute modification de paramètre après avoir vu les données doit être consignée dans [`TUNING_LOG.md`](TUNING_LOG.md) (contrôlé automatiquement par `scripts/check_tuning_log.py`), ce qui rétrograde immédiatement l'analyse du statut de *test* à celui de simple *ajustement (fit)*.
4. **Contrôle automatique du langage :** `scripts/check_tier_language.py` et `tools/scientific_guardrail.py` vérifient à chaque contribution que les hypothèses Tier C ne sont jamais présentées comme des découvertes établies.

---

## 5. Questions fréquentes (FAQ)

### Avez-vous découvert la nature de la matière noire ?
**Non.** À ce stade, nos résultats certifiés sont de nature **mathématique** (géométrie arithmétique en Lean 4) et **méthodologique** (calibrations numériques, recensement de littérature, protocoles anti-biais). L'interprétation physique reste une hypothèse ouverte et non démontrée.

### Si le pont physique est bloqué (F5b), pourquoi continuer ?
Parce que la recherche fondamentale avance justement en cartographiant ce qui fonctionne **et** ce qui bloque :
- Les résultats mathématiques certifiés en Lean 4 sur les surfaces K3 (`X₃`, `X₄`) ont une valeur propre, indépendante de la cosmologie.
- Le volet expérimental (`Stream 3`) développe des outils reproductibles pour tester des fenêtres astrophysiques concrètes (comme la matière noire floue mixte dans les spectres Lyman-$\alpha$ de DESI) avec un niveau de rigueur rarement automatisé de bout en bout.

### Qu'est-ce que l'interface 3D « Cosmic Loom » sur le site ?
L'application web interactive ([https://darkmatter.socrate-ai-lab.com/](https://darkmatter.socrate-ai-lab.com/)) est un **démonstrateur pédagogique et technique** qui illustre la visualisation 3D de secteurs galactiques et le concept de calcul distribué citoyen. Il s'agit d'un bac à sable exploratoire et visuel, clairement séparé des résultats scientifiques certifiés.

### Comment puis-je explorer ou contribuer au projet ?
Tout est open source :
- **Explorer le code et les preuves :** consultez [`VISION.md`](VISION.md), [`NO_PREDICTION_BRANCH.md`](NO_PREDICTION_BRANCH.md) et [`papers/stream3_status_note_2026_10_08.pdf`](papers/stream3_status_note_2026_10_08.pdf).
- **Vérifier nos garde-fous localement :** clonez le dépôt et lancez `python3 scripts/check_tier_language.py` et `python3 tools/scientific_guardrail.py`.
- **Proposer des critiques ou améliorations :** ouvrez une *Issue* ou une *Pull Request* sur [GitHub](https://github.com/xaviercallens/DarkMatterK3-Home.github.io) — la relecture critique est au cœur de la méthode scientifique.

---

## 6. Liens rapides

- 🌐 **Version web illustrée de ce guide :** [https://darkmatter.socrate-ai-lab.com/vulgarisation.html](https://darkmatter.socrate-ai-lab.com/vulgarisation.html)
- 🌌 **Démonstrateur interactif 3D (bac à sable visuel) :** [https://darkmatter.socrate-ai-lab.com/](https://darkmatter.socrate-ai-lab.com/)
- 📄 **Note de statut scientifique Stream 3 (PDF, oct. 2026) :** [`papers/stream3_status_note_2026_10_08.pdf`](papers/stream3_status_note_2026_10_08.pdf)
- 🧭 **Charte épistémique et vision commune :** [`VISION.md`](VISION.md)
- 🛑 **Transparence sur les blocages physiques (F5b) :** [`NO_PREDICTION_BRANCH.md`](NO_PREDICTION_BRANCH.md)
- 💻 **Dépôt GitHub :** [https://github.com/xaviercallens/DarkMatterK3-Home.github.io](https://github.com/xaviercallens/DarkMatterK3-Home.github.io)
