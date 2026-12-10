# ÉLORA Boutique — Streamlit Demo

A self-contained ladies-wear boutique landing page with 10 sample products, local image assets, category filtering, search, sample sale pricing, and a session-based demo shopping bag. No phone number, WhatsApp, login, or payment integration is included.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Extract this ZIP.
2. Push the contents of this folder to a GitHub repository.
3. In Streamlit Community Cloud, choose **New app** and select the repository, branch, and `app.py`.
4. Deploy. Keep the `images/` folder in the same repository as `app.py`.

## Customize

- Change the boutique name and text in `app.py` (currently ÉLORA).
- Update the `PRODUCTS` list with real product names and prices.
- Replace the sample artwork in `images/` with your own product photographs, keeping the same filenames or updating the paths in `PRODUCTS`.
- The Christmas/New Year sale is sample copy; update the offer and validity before publishing.

## Image note

This ZIP contains locally generated editorial placeholder artwork so the website works without external image downloads. Replace it with your actual product photos before using the site as a real storefront.
