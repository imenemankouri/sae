# MoodAligner

## Test de commit 
1er commit effecué par Amel

2e commit effectué par Mélissa

3e commit effectué par Imène 

4e commit effectué par Lynda

5e commit effectué par Kenza

## Lancer le projet

1. Créer la base : exécuter `sql/creation.sql` puis `sql/donnees.sql` (dans phpMyAdmin, ou `mariadb -u root < sql/creation.sql`).
2. Installer les outils Python, une seule fois :

       python -m venv .venv
       source .venv/bin/activate        (Windows : .venv\Scripts\activate)
       pip install -r requirements.txt

3. Lancer l'application : `python app.py`, puis ouvrir http://127.0.0.1:5000
4. Vérifier que Python lit la base : ouvrir http://127.0.0.1:5000/api/test-bdd

Par défaut, la connexion utilise l'utilisateur `root` sans mot de passe (XAMPP). Si votre base a un autre utilisateur ou un mot de passe, définissez avant de lancer : `MOODALIGNER_DB_USER` et `MOODALIGNER_DB_PASSWORD` (voir `src/connexion.py`).

Les échanges entre la page et le serveur sont décrits dans `docs/contrat-json.md`.
