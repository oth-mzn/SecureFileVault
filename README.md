# SecureFileVault

Application Python de chiffrement et de déchiffrement de fichiers à l'aide d'un mot de passe.

## Présentation

SecureFileVault est un projet personnel qui permet de protéger des fichiers grâce à un système de chiffrement par mot de passe.

Le chiffrement repose sur AES-256-GCM. Le mot de passe est transformé en clé cryptographique grâce à Scrypt.

## Fonctionnalités

- Sélection d'un fichier depuis l'interface graphique.
- Chiffrement d'un fichier avec un mot de passe.
- Déchiffrement avec le mot de passe d'origine.
- Prise en charge de différents formats de fichiers (PDF, TXT, PNG, JPG, etc.).
- Vérification de l'intégrité des fichiers lors du déchiffrement.
- Interface graphique développée avec Tkinter.

## Technologies utilisées

- Python
- Tkinter
- AES-256-GCM
- Scrypt
- Cryptography

## Prérequis

- Python 3.10 ou supérieur
- Tkinter (généralement inclus avec Python sous Windows)
- Git

## Installation

Cloner le dépôt :

```bash
git clone https://github.com/oth-mzn/SecureFileVault.git
cd SecureFileVault
```

Créer un environnement virtuel :

```bash
python -m venv .venv
```

Activer l'environnement sous Windows :

```powershell
.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

Lancer l'application :

```bash
python main.py
```

## Fonctionnement

Lors du chiffrement, un sel et un nonce aléatoires sont générés.

Scrypt permet de dériver une clé de 256 bits à partir du mot de passe. Cette clé est ensuite utilisée par AES-256-GCM pour chiffrer le fichier.

Le fichier chiffré est enregistré avec l'extension `.enc`.

Pour retrouver le contenu d'origine, il faut utiliser le même mot de passe. AES-GCM permet également de vérifier que le fichier n'a pas été modifié.

## Auteur

Othmane Meziane
