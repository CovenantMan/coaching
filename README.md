# coaching

Base repository for Agent Coach.

## trainingsberater

Managed Agent (Mistral Agents SDK), der als persönlicher Trainingsberater für
lauforientiertes Hybridtraining berät: Laufen hat Priorität vor Krafttraining,
Trainingsplanung und -analyse basieren auf dem Profil in `instructions.md`.

- `main.py` – Agent-Definition (`name = "trainingsberater"`, Modell `mistral-large-latest`, keine Tools/Connector)
- `instructions.md` – vollständiger Trainingsberater-Prompt (Instructions)
- `Dockerfile`, `pyproject.toml`, `uv.lock`, `.python-version` – Deployment via `mistral agents deploy`

### Lokal testen

```bash
cp .env.example .env  # MISTRAL_API_KEY eintragen
uv run --env-file .env python main.py
uv run --env-file .env agents chat
```

### Deployten (Mistral-managed)

Voraussetzung: gepushtes Commit, GitHub-Connector in Mistral Studio mit Zugriff auf dieses Repository,
API-Key eines Users mit Workspace-Rolle „Workflows access".

```bash
uv run --env-file .env agents deploy
uv run --env-file .env agents chat trainingsberater
```
