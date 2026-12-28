# ShelfLife on GitHub Codespaces (temporary backend)

This is the no-Render-cost development/testing route. Keep the production architecture unchanged:

- Netlify: static frontend (`frontend/`)
- Render: future hosted FastAPI backend and ML model
- Persistent storage: SQLite for the prototype; Render Persistent Disk when moving to Render

Codespaces temporarily runs the same FastAPI application. It is not permanent hosting: forwarded URLs are tied to a running Codespace, processes stop when the Codespace stops, and usage is subject to your GitHub Codespaces quota/billing settings.

## 1. Create the Codespace

1. Push the complete contents of this repository to GitHub (the `backend/`, `frontend/`, `data/`, `docs/`, `tests/`, `render.yaml`, and `netlify.toml` must be at repository root).
2. On GitHub, open the repository.
3. Select **Code → Codespaces → Create codespace on main**.
4. Wait for setup to finish. The `.devcontainer/devcontainer.json` installs the Python requirements and forwards port `8000`.

## 2. Make sure `data/raw/hierarchical_sales_data.csv` exists in the Codespace (commit it to GitHub before creating the Codespace, or upload it into that path), then train the model

In the Codespaces terminal, from the repository root, run:

```bash
python backend/scripts/train_model.py
```

Wait for training to finish successfully. This should create the model artifact and evaluation report under `backend/app/ml/artifacts/`. If training fails, do not continue as if the model is ready; inspect the terminal error first.

## 3. Start the API

Run this from the repository root:

```bash
SHELFLIFE_CORS_ORIGINS=https://shelflife-tool.netlify.app uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```

Keep this terminal process running.

## 4. Make the forwarded port public for Netlify testing

1. Open the **Ports** tab in Codespaces.
2. Find port `8000`.
3. Change **Port Visibility** from Private to **Public**. Only do this for this test API; anyone with the URL can reach it.
4. Copy the forwarded address. It should look like `https://<codespace-name>-8000.app.github.dev`.
5. Test `<forwarded-address>/api/health` in a browser. It should return JSON with `status: "ok"`.

Do not share the public URL beyond people who need to test the project. The prototype API does not implement user authentication.

## 5. Point the Netlify frontend to Codespaces

Edit `frontend/js/config.js` in the GitHub repository and replace the local API URL with the exact forwarded HTTPS URL, without a trailing slash:

```javascript
window.SHELFLIFE_CONFIG = {
  API_BASE_URL: "https://<codespace-name>-8000.app.github.dev"
};
```

Commit and push this change. Netlify should automatically redeploy the site if it is connected to this repository. If Netlify is deployed manually, trigger a new deploy after updating the config.

The API's CORS setting above permits the deployed Netlify origin `https://shelflife-tool.netlify.app`.

## 6. Verify

- Open `https://shelflife-tool.netlify.app/`.
- Check that the API status is online.
- Open Model Lab and confirm the evaluation report loads.
- Add a test inventory item, refresh, and confirm it remains while the same Codespace filesystem is retained.

## 7. When you stop testing

Stopping the Codespace stops the API process and the Netlify frontend will show the API as offline. Restart the Codespace, rerun the API command, and check whether the forwarded URL is unchanged. If it changes, update `frontend/js/config.js` and redeploy Netlify.

Codespaces stops after inactivity and has a maximum lifetime. Save work with Git commits and pushes. Do not treat the Codespace filesystem as production-grade persistent storage.

## 8. Later move to Render

When ready to deploy on Render, use the existing `render.yaml` and `DEPLOYMENT.md`. Change the frontend API URL from the Codespaces forwarded URL to the Render service URL. The Netlify + Render + persistent database architecture remains unchanged.
