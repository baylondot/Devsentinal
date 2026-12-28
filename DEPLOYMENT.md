# ShelfLife deployment guide

This repository is intentionally kept as one project with two deployment targets and one persistent database location:

- **Netlify** serves the static frontend in `frontend/`.
- **Render** runs the FastAPI backend and loads the trained scikit-learn model.
- **Render Persistent Disk** stores the SQLite database at `/var/data/shelflife.db` so inventory changes survive backend restarts and redeploys.

## 1. Push the complete folder to GitHub

1. Extract the ZIP.
2. Create a new GitHub repository named `shelflife` (or another name).
3. Upload/commit the contents of the extracted `shelflife/` folder. The `frontend`, `backend`, `data`, `docs`, `tests`, `netlify.toml`, and `render.yaml` must all be in the repository root as shown in the README.

## 2. Deploy the backend on Render

1. In Render, choose **New → Blueprint** and connect the GitHub repository.
2. Render reads `render.yaml` and configures the FastAPI web service.
3. The blueprint specifies a **Starter** web service and a 1 GB persistent disk mounted at `/var/data`. A persistent disk requires a paid Render web-service plan. The disk is where the SQLite database is stored.
4. The build command installs Python requirements and trains the scikit-learn model from the committed `data/raw/hierarchical_sales_data.csv` file. The training script saves the model artifact and evaluation report into `backend/app/ml/artifacts/`.
5. After deployment, copy the service URL, for example `https://shelflife-api.onrender.com`.

If you deploy manually instead of using the Blueprint, use:

- Build command: `pip install -r backend/requirements.txt && python backend/scripts/train_model.py`
- Start command: `uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT`
- Health check path: `/api/health`
- `SHELFLIFE_DATABASE_PATH=/var/data/shelflife.db`
- `SHELFLIFE_CORS_ORIGINS=https://YOUR-SITE.netlify.app`
- Add a persistent disk mounted at `/var/data` (1 GB is enough for this starter project).

Do not omit the persistent disk or the database path environment variable in production. Without a persistent disk, Render's normal service filesystem is ephemeral and SQLite data can be lost on redeploy/restart.

## 3. Connect and deploy the frontend on Netlify

1. In Netlify, choose **Add new site → Import an existing project** and connect the same GitHub repository.
2. The included `netlify.toml` configures the `frontend` directory as the site base and publish directory.
3. Before the first production deploy, edit `frontend/js/config.js` and replace the local URL with the Render URL:

   `window.SHELFLIFE_CONFIG = { API_BASE_URL: "https://YOUR-RENDER-SERVICE.onrender.com" };`

4. In `render.yaml` (or the Render service environment settings), replace `https://YOUR-SITE.netlify.app` with the actual Netlify site URL in `SHELFLIFE_CORS_ORIGINS`, then redeploy the Render service.
5. Trigger/retry the Netlify deploy after changing `config.js`.

## 4. Verify the live application

- Open `https://YOUR-RENDER-SERVICE.onrender.com/api/health`. The API should return a JSON health response and indicate whether the model is ready.
- Open `https://YOUR-RENDER-SERVICE.onrender.com/docs` to inspect the FastAPI endpoints.
- Open the Netlify site and check that inventory loads from the API.
- Add a test inventory item, refresh the page, and confirm it remains. For a stronger persistence check, redeploy/restart the Render service and confirm the item remains afterward.

## Storage notes and limits

This starter project uses SQLite on a Render persistent disk to keep the database layer simple and easy to explain in a student viva. Render persistent disks are attached to one service instance, so this setup is appropriate for a single-instance academic MVP. It is not intended for horizontal scaling or concurrent multi-instance production traffic. A future production-scale version should migrate the repository layer to managed PostgreSQL.

The trained ML model is a deploy-time artifact produced by the Render build command. The persistent disk is for runtime application data such as inventory records; it is not used as the model-artifact directory.
