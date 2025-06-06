# 🧬 Electrophoresis Analysis Tool (Django)

![Django](https://img.shields.io/badge/Django-5.2.1-green) ![Biopython](https://img.shields.io/badge/BioPython-1.80-blue) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-purple) ![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-yellow)

Un outil web pour simuler des résultats d'électrophorèse à partir de séquences ADN au format GenBank.

## ✨ Fonctionnalités

### 🧪 Analyse ADN
- Téléversement de fichiers `.gb` (GenBank)
- Sélection d'enzymes de restriction
- Digestion enzymatique via BioPython
- Génération d'images PNG de gels simulés

### 👤 Gestion utilisateurs
- Historique des analyses pour utilisateurs connectés
- Fonctionnalité pour utilisateurs anonymes
- Interface admin pour gestion des tâches

### 🛡️ Sécurité
- Authentification Django sécurisée
- Isolation des données par utilisateur
---

## 🚀 Installation complète

### 1. Cloner le projet

```bash
git clone git@github.com:Mapathefaye/progweb-v2-2025.git
cd electrophorese
```

### 2. Créer un environnement virtuel

```bash
python -m venv env
source env/bin/activate  # Sur Linux/macOS
env\Scripts\activate     # Sur Windows
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Appliquer les migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Créer un superutilisateur (optionnel)

```bash
python manage.py createsuperuser
```

### 6. Lancer le serveur

```bash
python manage.py runserver
```

---

## 📥 Utilisation de l’application

### 1. Téléversement

- Accédez à [`http://127.0.0.1:8000/upload/`](http://127.0.0.1:8000/upload/)
- Téléversez un fichier GenBank `.gb`
- Choisissez une enzyme
- Cliquez sur **Analyser**

### 2. Résultat

- Nom de la séquence
- Longueurs des fragments
- Image PNG simulée
- Date et heure de la tâche
- Bouton **Télécharger le gel**

### 3. Gestion des utilisateurs

| Type d'utilisateur     | Accès aux tâches | Historique | Suppression |
|------------------------|------------------|------------|-------------|
| Anonyme                | ✅ Oui            | ❌ Non     | ❌ Non      |
| Connecté               | ✅ Oui            | ✅ Oui     | ❌ Non      |
| Admin (`/admin/`)      | ✅ Toutes         | ✅ Toutes  | ✅ Oui      |

---

## 🔒 Sécurité

- Tâches strictement privées (par utilisateur)
- Sécurité Django activée : CSRF, XSS, validation
- Aucun mot de passe en dur

---

## 📎 Fichiers inclus

- `requirements.txt` – Dépendances Python
- `README.md` – Ce fichier
- `rapport.txt` – Document explicatif du projet

---

## 👨‍🏫 Contexte

Projet encadré dans le cadre du Master AMI2B  
Année universitaire 2024–2025  
Enseignant référent : **bryan-brancotte**  
Date de rendu : **6 juin 2025**

