# WebPress

A Streamlit app that batch-converts images to WebP.

**Live app: [webpress.streamlit.app](https://webpress.streamlit.app/)**

## Before and after

The same photos as JPEG and WebP. Click an image to view it at full size, or see the file sizes in the [live app](https://webpress.streamlit.app/).

| Before (JPEG) | After (WebP) | Photo by |
|---|---|---|
| <a href="https://aiwebcontent.blob.core.windows.net/webpress/aurora-wu-o_WT6J29u_o-unsplash.jpg"><img src="https://aiwebcontent.blob.core.windows.net/webpress/aurora-wu-o_WT6J29u_o-unsplash.jpg" width="360" alt="Aurora Wu photo, JPG"></a> | <a href="https://aiwebcontent.blob.core.windows.net/webpress/aurora-wu-o_WT6J29u_o-unsplash.webp"><img src="https://aiwebcontent.blob.core.windows.net/webpress/aurora-wu-o_WT6J29u_o-unsplash.webp" width="360" alt="Aurora Wu photo, WEBP"></a> | Aurora Wu on Unsplash |
| <a href="https://aiwebcontent.blob.core.windows.net/webpress/john-towner-3Kv48NS4WUU-unsplash.jpg"><img src="https://aiwebcontent.blob.core.windows.net/webpress/john-towner-3Kv48NS4WUU-unsplash.jpg" width="360" alt="John Towner photo, JPG"></a> | <a href="https://aiwebcontent.blob.core.windows.net/webpress/john-towner-3Kv48NS4WUU-unsplash.webp"><img src="https://aiwebcontent.blob.core.windows.net/webpress/john-towner-3Kv48NS4WUU-unsplash.webp" width="360" alt="John Towner photo, WEBP"></a> | John Towner on Unsplash |
| <a href="https://aiwebcontent.blob.core.windows.net/webpress/kalen-emsley-Bkci_8qcdvQ-unsplash.jpg"><img src="https://aiwebcontent.blob.core.windows.net/webpress/kalen-emsley-Bkci_8qcdvQ-unsplash.jpg" width="360" alt="Kalen Emsley photo, JPG"></a> | <a href="https://aiwebcontent.blob.core.windows.net/webpress/kalen-emsley-Bkci_8qcdvQ-unsplash.webp"><img src="https://aiwebcontent.blob.core.windows.net/webpress/kalen-emsley-Bkci_8qcdvQ-unsplash.webp" width="360" alt="Kalen Emsley photo, WEBP"></a> | Kalen Emsley on Unsplash |
| <a href="https://aiwebcontent.blob.core.windows.net/webpress/luca-bravo-zAjdgNXsMeg-unsplash.jpg"><img src="https://aiwebcontent.blob.core.windows.net/webpress/luca-bravo-zAjdgNXsMeg-unsplash.jpg" width="360" alt="Luca Bravo photo, JPG"></a> | <a href="https://aiwebcontent.blob.core.windows.net/webpress/luca-bravo-zAjdgNXsMeg-unsplash.webp"><img src="https://aiwebcontent.blob.core.windows.net/webpress/luca-bravo-zAjdgNXsMeg-unsplash.webp" width="360" alt="Luca Bravo photo, WEBP"></a> | Luca Bravo on Unsplash |
| <a href="https://aiwebcontent.blob.core.windows.net/webpress/luca-micheli-ruWkmt3nU58-unsplash.jpg"><img src="https://aiwebcontent.blob.core.windows.net/webpress/luca-micheli-ruWkmt3nU58-unsplash.jpg" width="360" alt="Luca Micheli photo, JPG"></a> | <a href="https://aiwebcontent.blob.core.windows.net/webpress/luca-micheli-ruWkmt3nU58-unsplash.webp"><img src="https://aiwebcontent.blob.core.windows.net/webpress/luca-micheli-ruWkmt3nU58-unsplash.webp" width="360" alt="Luca Micheli photo, WEBP"></a> | Luca Micheli on Unsplash |

## Features

- Converts JPEG, PNG, GIF, BMP, TIFF, WebP, AVIF, HEIC/HEIF and ICO files
- Automatic high-quality settings for web apps, PWAs and static sites
- Keeps transparency and animation, and corrects photo rotation
- Downloads files one at a time or together as a ZIP
- Reset button to start a new batch without refreshing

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

---

Copyright 2026 - Hashim Hilal
