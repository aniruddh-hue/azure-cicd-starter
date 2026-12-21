# azure-cicd-starter

A tiny Flask app used to learn CI/CD with GitHub Actions and Azure at Rs 0.

Run locally:

    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements-dev.txt
    ruff check . && pytest -v
    flask --app app run
