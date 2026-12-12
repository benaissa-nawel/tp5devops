import argparse
import os
from pathlib import Path
from huggingface_hub import HfApi


def main():
    parser = argparse.ArgumentParser(
        description="Livraison SecureIDS vers Hugging Face Spaces"
    )
    parser.add_argument("--repo-id", required=True, help="UTILISATEUR/NOM-DU-SPACE")
    parser.add_argument("--folder", default=".", help="Dossier racine du projet")
    args = parser.parse_args()

    token = os.getenv("HF_TOKEN")
    if not token:
        raise SystemExit("Définir la variable d'environnement HF_TOKEN.")

    project_dir = Path(args.folder).resolve()
    required = [
        "Dockerfile",
        "requirements.txt",
        "README.md",
        "app/main.py",
        "model/ids_model.joblib",
    ]
    missing = [item for item in required if not (project_dir / item).exists()]
    if missing:
        raise SystemExit("Fichiers manquants : " + ", ".join(missing))

    # Éviter de transférer les caches Python, les environnements virtuels
    # et les fichiers temporaires de développement.
    ignored = [
        ".git/*", "**/.git/*",
        ".pytest_cache/*", "**/.pytest_cache/*",
        "__pycache__/*", "**/__pycache__/*",
        "*.pyc", "**/*.pyc",
        ".venv/*", "**/.venv/*",
        "venv/*", "**/venv/*",
        "tests/*", "postman/*", "scripts/*",
        "Fiche_TP_Continuous_Delivery_IDS.tex",
        "TESTS_LOCAUX.txt", "CD.py", ".gitignore",
    ]

    api = HfApi(token=token)
    api.repo_info(repo_id=args.repo_id, repo_type="space")
    api.upload_folder(
        folder_path=str(project_dir),
        repo_id=args.repo_id,
        repo_type="space",
        ignore_patterns=ignored,
        commit_message="Deploy SecureIDS intrusion detection application",
    )
    print("Livraison envoyée.")
    print("Vérifier la reconstruction et le démarrage du Space.")


if __name__ == "__main__":
    main()
