# DHL 2.0 — Intelligent Shipment Control Tower

Streamlit wrapper for the original self-contained HTML dashboard. Both the interactive scenario simulation and calibrated comparative validation remain unchanged. This is an academic proof of concept, not an official DHL product.

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository and upload `app.py`, `index.html`, and `requirements.txt` to its root.
2. Sign in to https://share.streamlit.io/ with GitHub and choose Create app.
3. Select your repository, branch (usually `main`), and main file path `app.py`.
4. Optionally request the subdomain `dhl-2-0-control-tower` (subject to availability), then deploy.
5. Copy the generated streamlit.app URL. Check both views and export buttons before sharing.

## Run locally
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The source HTML is preserved byte-for-byte. The Python wrapper is syntax-checked; live deployment and browser interaction have not been tested in this environment.
