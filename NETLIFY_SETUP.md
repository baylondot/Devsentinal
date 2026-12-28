# Netlify frontend setup

ShelfLife's frontend is a static HTML/CSS/JavaScript site. The Python FastAPI backend and scikit-learn model are separate and must be running elsewhere.

## Option A: deploy from the main GitHub repository

1. Push the project to GitHub.
2. In Netlify, import the repository.
3. Netlify reads the root `netlify.toml`:
   - Base directory: `frontend`
   - Publish directory: `.`
   - Build command: none
4. The frontend defaults to `http://127.0.0.1:8000` in `frontend/js/config.js`.

That default is useful when the same person opens the Netlify page on the same computer where the local ShelfLife API is running. The backend CORS defaults include the known ShelfLife Netlify site and local development origin. For another Netlify domain, add that exact origin to `SHELFLIFE_CORS_ORIGINS` when starting the API.

**Important:** a visitor's browser interprets `127.0.0.1` as that visitor's own computer. It does not connect to your laptop from someone else's device. Keep the backend running on the same computer as the browser for this local-API arrangement.

## Option B: use the separate `netlify-frontend/` package

The project ZIP includes a separate folder named `netlify-frontend/`. To deploy it independently, drag that folder into Netlify Drop or connect it as a separate site. Its own `netlify.toml` publishes the folder root.

Before deployment, edit `netlify-frontend/js/config.js` if you want it to point to a hosted API instead of the default local API.

## Connect to Codespaces temporarily

1. Start the FastAPI API in Codespaces on port 8000.
2. In the Codespaces Ports tab, set port 8000 visibility to Public for testing and copy its forwarded HTTPS URL.
3. Set `API_BASE_URL` in the deployed frontend's `js/config.js` to that exact URL.
4. Ensure the backend's `SHELFLIFE_CORS_ORIGINS` includes the exact Netlify site origin.
5. Redeploy the frontend after changing its config.

The Codespace and API process must remain running. Forwarded URLs are temporary and may change.

## Later: hosted backend

When a permanent Python host is available, change `API_BASE_URL` to its HTTPS service URL, configure backend CORS to allow the Netlify origin, and redeploy the frontend.
