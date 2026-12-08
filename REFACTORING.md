# Travail n° 4 – Refactoring d'un code existant (GC-10)

| Fichier | Rôle |
|---|---|
| `ancien_code.py` | Version initiale **annotée** (commentaires `PROBLÈME n`) – non modifiée |
| `test_ancien_code.py` | Tests **avant** refactoring : figent le comportement initial, défauts compris |
| `demande.py` | Version **refactorisée** |
| `test_demande.py` | Tests **après** refactoring : comportement conservé + défauts corrigés |

Lancer les tests avant et après :

```bash
python -m pytest -v test_ancien_code.py     # avant
python -m pytest -v test_demande.py         # après
```

## 1. Problèmes de conception identifiés

| N° | Problème | Conséquence |
|---|---|---|
| 1 | Nom `traiter_client` peu explicite | On ne sait pas ce que fait la fonction |
| 2 | Validation, calcul, décision et affichage dans une seule fonction | Impossible de réutiliser ou de tester une partie seule |
| 3 | `if/else` imbriqués sur 5 niveaux | Code difficile à lire et à modifier |
| 4 | Arrêt à la première erreur | L'utilisateur corrige une erreur, en découvre une autre, etc. |
| 5 | Nom `None` ou `"   "` accepté | Demande sans client valide acceptée |
| 6 | `print()` au lieu d'un résultat | Résultat inexploitable par une API, une interface ou un test |
| 7 | Durée sans maximum (60 mois) ni contrôle d'entier | 120 mois ou 12,5 mois acceptés |
| 8 | Échéance = `montant / duree` | Faux dès qu'il y a des intérêts ; duplique `calculer_echeance` |
| 9 | Seuil `0.35` écrit en dur | Règle métier cachée dans le code |
| 10 | `traiter_client2` copie intégrale de `traiter_client` | Toute évolution doit être faite deux fois |
| 11 | Nom `traiter_client2` | Ne dit pas en quoi elle diffère (en rien) |

## 2. Répétitions de code

- `traiter_client2` est **identique** à `traiter_client` (problème 10) : 100 % du code est dupliqué.
- Le calcul `montant / duree` duplique (de façon erronée) `calculer_echeance` du Travail n° 2.
- Le motif « tester puis `print` puis `else` » est répété pour chaque champ.

## 3. Responsabilités mélangées → nouvelle organisation

| Responsabilité | Avant | Après (`demande.py`) |
|---|---|---|
| Validation des données | `if` imbriqués | `valider_demande()` → liste de **toutes** les erreurs |
| Calcul de l'échéance | `montant / duree` | `credit.calculer_echeance()` (Travail n° 2) |
| Décision d'acceptabilité | `if echeance <= revenu * 0.35` | `est_acceptable()` + constante `SEUIL_ENDETTEMENT` |
| Présentation | `print()` partout | `formater_resultat()` uniquement |
| Enchaînement | – | `evaluer_demande()` → `ResultatDemande` (sans affichage) |
| Compatibilité | `traiter_client()` | `traiter_client()` conservé : affiche le même texte |

## 4. Justification des transformations

| Transformation | Avant | Après | Justification |
|---|---|---|---|
| Suppression du doublon | 2 fonctions identiques | 1 seule chaîne de traitement | Une évolution = une seule modification (problème 10) |
| Validation à plat | `if/else` imbriqués | une condition par règle, à la suite | Lisibilité ; ajout d'une règle = une ligne (problème 3) |
| Toutes les erreurs | 1re erreur seulement | liste complète | L'utilisateur corrige tout en une fois (problème 4) |
| Résultat structuré | `print()`, renvoie `None` | `ResultatDemande(acceptable, erreurs, echeance)` | Exploitable par d'autres composants (problème 6) |
| Présentation isolée | `print()` dans la logique | `formater_resultat()` | Changer les messages sans toucher à la logique |
| Seuil nommé | `0.35` en dur | `SEUIL_ENDETTEMENT = 0.35` | Règle métier visible, modifiable en un seul endroit (problème 9) |
| Validation du nom | `nom == ""` | refuse aussi `None` et `"   "` | Défaut corrigé (problème 5) |
| Validation de la durée | `duree <= 0` | entier entre 1 et `DUREE_MAX_MOIS` (60) | Défaut corrigé (problème 7) |
| Calcul de l'échéance | `montant / duree` | `calculer_echeance(montant, taux, duree)` | Prend en compte les intérêts ; réutilise du code déjà testé (problème 8) |
| Nouveau paramètre | – | `taux_mensuel=0` (facultatif) | Valeur par défaut 0 : les anciens appels donnent le même résultat |
| Nouvelle validation | – | taux négatif refusé (`TAUX_INVALIDE`) | Nécessaire depuis l'ajout du taux |

### Comportement conservé / modifié

- **Conservé** (prouvé par `test_meme_affichage_que_la_version_initiale`) : pour une demande valide
  ou ne comportant qu'une erreur, le nouveau `traiter_client` affiche **exactement** le même texte
  que l'ancien.
- **Modifié volontairement** (défauts identifiés, chacun couvert par un test) : nom vide ou absent,
  durée hors 1–60 ou non entière, affichage de toutes les erreurs, prise en compte des intérêts,
  taux négatif.

## 5. Analyse

**Pourquoi la duplication est-elle un risque ?**
Une règle dupliquée doit être modifiée à chaque endroit où elle apparaît. Si une copie est oubliée,
les deux versions donnent des résultats différents pour la même demande : le défaut est silencieux,
car chaque fonction « marche » isolément. Plus le code est copié, plus le coût et le risque de chaque
évolution augmentent.

**Passage du seuil de 35 % à 30 % :**

| Version | Endroits à modifier |
|---|---|
| Initiale | **2** : le `0.35` de `traiter_client` et celui de `traiter_client2` (risque d'en oublier un) |
| Refactorisée | **1** : la constante `SEUIL_ENDETTEMENT` (vérifié par `test_changer_le_seuil_ne_demande_qu_une_modification`) |
