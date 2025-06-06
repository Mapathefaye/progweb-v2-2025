# progweb-v2-2025 - Analyse d'Électrophorèse (Django)

Ce projet permet d’analyser une séquence ADN à l’aide d’un fichier GenBank. L’outil génère une image simulée d’électrophorèse basée sur la digestion enzymatique de la séquence.

---

## 📌 Fonctionnalités principales

- Téléversement de séquences au format `.gb` (GenBank)
- Choix d’une enzyme de restriction
- Parsing et digestion via BioPython
- Génération d’image PNG de gel d’électrophorèse
- Gestion d’historique personnel des tâches pour les utilisateurs connectés
- Support des utilisateurs anonymes
- Suppression des tâches via `/admin/` (réservé à l’administrateur)

---

## 🔧 Technologies utilisées

- Django 5.2.1
- BioPython (lecture GenBank + enzymes)
- Pillow (génération d’images)
- PostgreSQL (avec ArrayField)
- Bootstrap 5 (interface utilisateur)

---

## 🚀 Installation

1. **Cloner le projet**

```bash
git clone <git@github.com:Mapathefaye/progweb-v2-2025.git>
cd electrophorese

---

2. **creer un environnemnt virtuel**

```bash
python -m venv env
source env/bin/activate  # Linux/macOS
env\Scripts\activate     # Windows

3. **Installer les dépendances**

```bash
pip install -r requirements.txt

4. **Lancer les migrations**

```bash
python manage.py makemigrations
python manage.py migrate

5. Lancer le serveur local

```bash
python manage.py runserver
📥 Utilisation de l’application

⚙️ 1. Téléversement
Rendez-vous sur /upload/
Choisissez un fichier GenBank (.gb)
Sélectionnez une enzyme
Cliquez sur Analyser
🖼️ 2. Résultat affiché
Après soumission :

Vous êtes redirigé vers une page de résultat
Vous verrez :
Le nom de la séquence
Les fragments générés
L’image PNG simulant le gel
La date de la tâche
Un bouton Télécharger le gel
👤 3. Utilisateur connecté
Si vous êtes connecté :
Vos tâches sont sauvegardées
Accès à l'historique via "Voir mes tâches"
Si vous êtes anonyme :
Vous pouvez utiliser l’outil, mais pas accéder à un historique
