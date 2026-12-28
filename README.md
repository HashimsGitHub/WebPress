# WebPress

A Streamlit app that batch-converts images to WebP.

## Features

- Converts JPEG, PNG, GIF, BMP, TIFF, WebP, AVIF, HEIC/HEIF and ICO files
- Automatic high-quality settings for web apps, PWAs and static sites
- Keeps transparency and animation, and corrects photo rotation
- Downloads files one at a time or together as a ZIP

## Limits

- 25 MB per file
- 16,383 pixels per side
- 50 million pixels per image, counting all animation frames
- No SVG, camera RAW or multi-page TIFF
- Camera and GPS metadata isn't copied to the converted files

## Run locally

```bash
git clone https://github.com/YOUR-USERNAME/webpress.git
cd webpress
pip install -U -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push `app.py`, `requirements.txt` and `README.md` to a GitHub repository.
2. Sign in at [share.streamlit.io](https://share.streamlit.io) with GitHub.
3. Choose **Create app**, then deploy from your repository.
4. Select your branch, set the main file path to `app.py`, and click **Deploy**.
