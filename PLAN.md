# Azure CI/CD starter plan (target cost: ₹0)

Assumptions: 1 USD ≈ ₹92 (Dec 2026). Region: Central India. Prices change, so the budget alert in Step 0 is your safety net.

| # | When | What | Why | Cost (₹) |
|---|------|------|-----|----------|
| 0 | Today, before anything else | In Azure portal: Cost Management → Budgets → create a ₹100/month budget with email alerts at 50% and 100%. Use Cloud Shell in **ephemeral session** mode (no storage account). | A blank pay-as-you-go account has no spending cap; the alert tells you within a day if something bills. Ephemeral Cloud Shell avoids the storage account Cloud Shell normally creates. | 0 |
| 1 | Today | Create a GitHub repo and push the files in this folder (Flask app + 3 tests). | CI needs code and tests to run. | 0 (GitHub Actions: unlimited on public repos, 2,000 free min/month on private) |
| 2 | Today | Push `.github/workflows/ci.yml`. Watch it pass in the Actions tab, then break a test on purpose and watch it fail. | This is CI: every push is checked automatically. Seeing a red build is the point. | 0 (~1 min per run) |
| 3 | Day 2 | `az group create` + App Service plan **F1 (Free) Linux** + web app (Python 3.12). | F1 is a free hosting target (60 CPU-min/day, 1 GB RAM, no slots). Enough for a demo app. | 0 |
| 4 | Day 2 | Entra app registration + federated credential for your repo; give it Contributor on **that resource group only**. Add the 3 IDs as GitHub secrets. | OIDC lets GitHub log in to Azure with short-lived tokens, so no password is stored anywhere. Scoping to one RG limits damage. | 0 |
| 5 | Day 3 | Add a `deploy` job that runs after tests pass on `main` and deploys with `azure/webapps-deploy`. | This is CD: a merged change goes live with no manual steps. | 0 |
| 6 | Week 2 | Build a Docker image, push to GitHub Container Registry, deploy to **Azure Container Apps (consumption, min replicas 0)**. Skip Azure Container Registry. | Containers are how most real pipelines ship. Container Apps has a monthly free grant and scales to zero; ACR Basic would cost ~₹460/month. | 0 within the free grant |
| 7 | When done | `az group delete -n <rg> --yes` | Nothing left running means nothing billed. | 0 |
| Later | Optional | AKS, only for a few hours, priced before we create it. | AKS nodes are VMs and bill by the hour. | Paid, will estimate first |
