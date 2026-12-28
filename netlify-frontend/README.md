# ShelfLife Netlify frontend

This folder is a standalone static frontend package. Deploy this folder as the Netlify site root.

The default API URL in `js/config.js` is `http://127.0.0.1:8000`, intended for testing from the same computer where the ShelfLife FastAPI backend is running. For a hosted backend, replace it with the backend's HTTPS URL and configure CORS on the backend to allow your Netlify site origin.

A Netlify deployment only hosts the frontend. It does not host the Python API, SQLite database, or scikit-learn model.
