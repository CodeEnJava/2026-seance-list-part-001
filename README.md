# 2026-seance-list-part-001
# 🎯 Mini-projet — Gestionnaire de notes

## S-PYTH-2000 — Les listes en Python

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Niveau](https://img.shields.io/badge/Niveau-Débutant-green)
![Durée](https://img.shields.io/badge/Durée-2%20à%203%20heures-orange)
![Thème](https://img.shields.io/badge/Thème-Listes%20Python-purple)

---

## 📚 Présentation

Ce mini-projet a pour objectif de mettre en pratique les **listes Python** à travers la réalisation d'un petit programme de **gestion de notes**.

L'apprenant doit développer progressivement une application permettant à un enseignant de manipuler une liste de notes et d'effectuer différentes opérations :

* afficher les notes ;
* ajouter une note ;
* supprimer une note ;
* rechercher une note ;
* calculer la moyenne ;
* afficher la meilleure note ;
* afficher la moins bonne note ;
* trier les notes.

Le projet permet de réinvestir les notions étudiées précédemment, notamment les **variables**, les **conditions** et les **boucles**.

> 💡 **Important :** cette version du projet est volontairement réalisée **sans utiliser de fonctions personnalisées** (`def`). L'objectif est de se concentrer sur la découverte et la manipulation des listes.

---

# 🎯 Objectifs pédagogiques

À l'issue du projet, l'apprenant sera capable de :

* créer une liste en Python ;
* accéder aux éléments d'une liste ;
* modifier le contenu d'une liste ;
* parcourir une liste avec une boucle `for` ;
* ajouter un élément avec `append()` ;
* supprimer un élément avec `remove()` ;
* rechercher un élément avec `in` ;
* déterminer le nombre d'éléments avec `len()` ;
* calculer une somme avec `sum()` ;
* rechercher une valeur minimale avec `min()` ;
* rechercher une valeur maximale avec `max()` ;
* trier une liste avec `sort()` ;
* utiliser une liste dans une boucle `while` ;
* construire un menu interactif.

---

# 🧠 Prérequis

Avant de commencer ce projet, l'apprenant doit connaître les notions suivantes :

### Variables

```python
nom = "Alice"
age = 25
note = 15
```

### Saisie clavier

```python
nom = input("Entrez votre nom : ")
```

### Conversion

```python
note = float(input("Entrez une note : "))
```

### Conditions

```python
if condition:
    ...
elif autre_condition:
    ...
else:
    ...
```

### Boucle `for`

```python
for element in liste:
    print(element)
```

### Boucle `while`

```python
while condition:
    ...
```

---

# 🛠️ Notions Python utilisées

Le projet doit utiliser uniquement les notions suivantes :

```text
variables
input()
if / elif / else
for
while
list
append()
remove()
in
len()
sum()
min()
max()
sort()
```

### 🚫 Notion volontairement exclue

Pour cette version, les fonctions personnalisées ne sont pas utilisées :

```python
def ma_fonction():
    ...
```

La modularisation par fonctions pourra faire l'objet d'une évolution ultérieure du projet.

---

# 🧑‍💻 Énoncé du projet

Vous devez réaliser un programme permettant à un enseignant de gérer une liste de notes.

Au démarrage du programme, la liste contient les notes suivantes :

```python
notes = [12, 15, 14, 17, 10]
```

Le programme doit ensuite afficher un menu permettant à l'utilisateur de choisir une opération.

---

# 📋 Menu principal

Le programme doit proposer le menu suivant :

```text
================================
       GESTION DES NOTES
================================

1 - Afficher les notes
2 - Ajouter une note
3 - Supprimer une note
4 - Calculer la moyenne
5 - Afficher la meilleure note
6 - Afficher la moins bonne note
7 - Rechercher une note
8 - Trier les notes
0 - Quitter

Votre choix :
```

Le menu doit être affiché **tant que l'utilisateur ne choisit pas `0`**.

---

# 1️⃣ Afficher les notes

Lorsque l'utilisateur choisit `1`, le programme doit afficher toutes les notes.

Exemple :

```text
Les notes sont :

12
15
14
17
10
```

La liste doit être parcourue avec une boucle `for`.

```python
for note in notes:
    print(note)
```

---

# 2️⃣ Ajouter une note

Lorsque l'utilisateur choisit `2`, le programme demande une nouvelle note.

Exemple :

```text
Entrez la note à ajouter : 16

La note 16 a été ajoutée !

Liste des notes :
[12, 15, 14, 17, 10, 16]
```

La méthode `append()` doit être utilisée.

```python
notes.append(note)
```

---

# 3️⃣ Supprimer une note

Lorsque l'utilisateur choisit `3`, le programme demande quelle note doit être supprimée.

Exemple :

```text
Entrez la note à supprimer : 10

La note 10 a été supprimée.
```

Le programme doit vérifier que la note existe avant de la supprimer.

```python
if note in notes:
    notes.remove(note)
    print("La note a été supprimée.")
else:
    print("Cette note n'existe pas.")
```

---

# 4️⃣ Calculer la moyenne

Lorsque l'utilisateur choisit `4`, le programme calcule la moyenne des notes.

Exemple :

```text
Notes : [12, 15, 14, 17, 10]

Moyenne : 13.6
```

La formule est :

```python
moyenne = sum(notes) / len(notes)
```

### ⚠️ Cas d'une liste vide

Le programme doit éviter une division par zéro.

```python
if len(notes) > 0:
    moyenne = sum(notes) / len(notes)
    print("Moyenne :", moyenne)
else:
    print("Aucune note disponible.")
```

---

# 5️⃣ Afficher la meilleure note

Lorsque l'utilisateur choisit `5`, le programme affiche la meilleure note.

Exemple :

```text
Meilleure note : 17
```

La fonction intégrée `max()` peut être utilisée :

```python
max(notes)
```

---

# 6️⃣ Afficher la moins bonne note

Lorsque l'utilisateur choisit `6`, le programme affiche la plus petite note.

Exemple :

```text
Moins bonne note : 10
```

La fonction intégrée `min()` peut être utilisée :

```python
min(notes)
```

---

# 7️⃣ Rechercher une note

Lorsque l'utilisateur choisit `7`, le programme demande une note à rechercher.

Exemple :

```text
Quelle note recherchez-vous ? 15

La note 15 est présente dans la liste.
```

Si la note n'existe pas :

```text
Quelle note recherchez-vous ? 18

La note 18 n'est pas présente dans la liste.
```

L'opérateur `in` doit être utilisé :

```python
if note in notes:
    print("La note est présente.")
else:
    print("La note n'est pas présente.")
```

---

# 8️⃣ Trier les notes

Lorsque l'utilisateur choisit `8`, les notes doivent être triées.

### Ordre croissant

```text
Notes avant le tri :
[12, 15, 14, 17, 10]

Notes après le tri :
[10, 12, 14, 15, 17]
```

Utiliser :

```python
notes.sort()
```

### Ordre décroissant

Le programme peut également proposer un tri décroissant :

```python
notes.sort(reverse=True)
```

Résultat :

```text
[17, 15, 14, 12, 10]
```

---

# 🔄 Fonctionnement général

Les différentes fonctionnalités doivent être intégrées dans une boucle `while`.

Structure générale attendue :

```python
notes = [12, 15, 14, 17, 10]

choix = ""

while choix != "0":

    # Affichage du menu

    choix = input("Votre choix : ")

    if choix == "1":
        # Afficher les notes

    elif choix == "2":
        # Ajouter une note

    elif choix == "3":
        # Supprimer une note

    elif choix == "4":
        # Calculer la moyenne

    elif choix == "5":
        # Meilleure note

    elif choix == "6":
        # Moins bonne note

    elif choix == "7":
        # Rechercher une note

    elif choix == "8":
        # Trier les notes

    elif choix == "0":
        print("Au revoir !")

    else:
        print("Choix incorrect.")
```

> ⚠️ Cette structure constitue uniquement le **squelette du programme**. Les différentes fonctionnalités doivent être complétées par l'apprenant.

---

# 🧪 Jeu de tests

Le programme devra être testé avec plusieurs situations.

| Test | Action                       | Résultat attendu            |
| ---- | ---------------------------- | --------------------------- |
| 1    | Afficher les notes           | Les 5 notes sont affichées  |
| 2    | Ajouter `16`                 | `16` apparaît dans la liste |
| 3    | Supprimer `10`               | `10` disparaît de la liste  |
| 4    | Rechercher `15`              | La note est trouvée         |
| 5    | Rechercher `18`              | La note n'est pas trouvée   |
| 6    | Calculer la moyenne          | La moyenne est affichée     |
| 7    | Afficher la meilleure note   | `17` est affiché            |
| 8    | Afficher la moins bonne note | `10` est affiché            |
| 9    | Trier                        | Les notes sont classées     |
| 10   | Choisir `0`                  | Le programme se termine     |

---

# ⭐ Défi — Nombre de notes validées

Une fois le programme terminé, ajouter une nouvelle fonctionnalité :

> Afficher le nombre de notes supérieures ou égales à `10`.

Exemple :

```text
Notes :
[12, 15, 8, 17, 10, 7, 14]

Nombre de notes supérieures ou égales à 10 : 5
```

Indication :

```python
compteur = 0

for note in notes:
    if note >= 10:
        compteur = compteur + 1
```

---

# ⭐⭐ Défi — Pourcentage de réussite

Calculer le pourcentage de notes supérieures ou égales à `10`.

Exemple :

```text
Nombre de notes : 10
Notes >= 10 : 7

Taux de réussite : 70 %
```

Formule :

```python
pourcentage = compteur / len(notes) * 100
```

⚠️ Ne pas oublier de vérifier que la liste n'est pas vide.

---

# 📁 Organisation du projet

Une organisation simple du dépôt GitHub peut être utilisée :

```text
S-PYTH-2000-gestion-notes/
│
├── README.md
│
└── gestion_notes.py
```

### Fichier `gestion_notes.py`

Ce fichier contient l'intégralité du programme.

À ce stade de la progression, **aucun fichier supplémentaire ni fonction personnalisée n'est nécessaire**.

---

# 📊 Critères d'évaluation

| Critère                             | Points |
| ----------------------------------- | -----: |
| Création et utilisation de la liste |      2 |
| Affichage des notes                 |      1 |
| Ajout d'une note                    |      1 |
| Suppression d'une note              |      1 |
| Recherche d'une note                |      1 |
| Calcul de la moyenne                |      2 |
| Meilleure / moins bonne note        |      1 |
| Tri des notes                       |      1 |
| Menu et boucle `while`              |      2 |
| Gestion des cas particuliers        |      2 |
| Lisibilité du code                  |      1 |
| **Total**                           | **15** |

---

# 🧠 Compétences mobilisées

À travers ce projet, l'apprenant développe les compétences suivantes :

* **C1 — Manipuler des données**
* **C2 — Utiliser une structure de données**
* **C3 — Parcourir une collection**
* **C4 — Utiliser des conditions**
* **C5 — Utiliser des boucles**
* **C6 — Concevoir un programme interactif**
* **C7 — Tester et corriger un programme**

---

# 🚀 Évolution du projet

Ce projet constitue une première étape dans l'apprentissage des **structures de données Python**.

La progression pourra ensuite être enrichie :

```text
Listes
   │
   ├── Parcours
   ├── Ajout / suppression
   ├── Recherche
   └── Tri
        │
        ▼
Fonctions
        │
        ▼
Dictionnaires
        │
        ▼
Listes de dictionnaires
        │
        ▼
Structures de données
```

Une évolution naturelle du projet consistera à gérer non plus uniquement les notes, mais également les **noms des apprenants**.

Exemple :

```text
Alice      → 15
Bob        → 12
Charlie    → 17
David      → 9
```

Cette évolution permettra d'introduire progressivement une nouvelle problématique :

> **Comment associer plusieurs informations à une même personne ?**

Cette question servira de transition vers la prochaine structure de données étudiée : **le dictionnaire Python**.

---

## 🏁 Résultat attendu

À la fin du projet, l'apprenant doit être capable de produire un programme fonctionnel permettant de gérer une liste de notes à partir d'un menu interactif.

Le programme doit être :

* fonctionnel ;
* lisible ;
* correctement indenté ;
* testé ;
* commenté lorsque cela est nécessaire ;
* réalisé sans fonctions personnalisées.
