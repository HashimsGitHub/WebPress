import io
import zipfile
from pathlib import Path
from urllib.request import Request, urlopen

import streamlit as st
from PIL import Image, ImageOps, ImageSequence
from pillow_heif import register_heif_opener

register_heif_opener()  # adds HEIC/HEIF support

MAX_FILE_MB = 25
QUALITY = 85  # high quality at web-friendly sizes
MAX_SIDE = 16_383              # WebP's own limit per side
MAX_TOTAL_PIXELS = 50_000_000  # width x height x frames, to protect memory
EXTENSIONS = ["jpg", "jpeg", "png", "gif", "bmp", "tif", "tiff",
              "webp", "avif", "heic", "heif", "ico"]
FORMATS = ["JPEG", "PNG", "GIF", "BMP", "TIFF", "WEBP", "AVIF", "HEIF", "ICO"]


def check(data):
    """Return why a file is rejected, or None if it's fine."""
    if len(data) > MAX_FILE_MB * 1_048_576:
        return f"larger than {MAX_FILE_MB} MB"
    try:
        # Reads the real content, so a renamed file doesn't get through
        with Image.open(io.BytesIO(data), formats=FORMATS) as img:
            frames = getattr(img, "n_frames", 1)
            if img.format == "MPO":
                frames = 1
            if img.format == "TIFF" and frames > 1:
                return "multi-page TIFFs aren't supported"
            if max(img.size) > MAX_SIDE:
                return f"a side is longer than {MAX_SIDE:,} pixels"
            if img.width * img.height * frames > MAX_TOTAL_PIXELS:
                return "too many pixels to process"
    except Image.DecompressionBombError:
        return "too many pixels to process"
    except Exception:
        return "unsupported or damaged image"
    return None


def normalise(frame):
    """Convert any Pillow mode to RGB or RGBA."""
    if frame.mode.startswith("I;16"):
        # Scale 16-bit down to 8-bit, otherwise highlights clip to white
        frame = frame.convert("I").point(lambda p: p / 256).convert("L")
    has_alpha = "A" in frame.getbands() or "transparency" in frame.info
    return frame.convert("RGBA" if has_alpha else "RGB")


@st.cache_data(show_spinner=False, max_entries=100)
def to_webp(data):
    out = io.BytesIO()
    with Image.open(io.BytesIO(data)) as img:
        options = {"format": "WEBP", "quality": QUALITY, "method": 6,
                   "alpha_quality": 100}
        # CMYK/grey profiles don't match RGB output, so only keep RGB ones
        if img.mode in ("RGB", "RGBA") and img.info.get("icc_profile"):
            options["icc_profile"] = img.info["icc_profile"]

        # MPO (some phone JPEGs) holds extra stills, not an animation
        if getattr(img, "is_animated", False) and img.format != "MPO":
            frames, durations = [], []
            for frame in ImageSequence.Iterator(img):
                frame.load()
                durations.append(frame.info.get("duration", 100))
                frames.append(frame.convert("RGBA"))
            frames[0].save(out, save_all=True, append_images=frames[1:],
                           duration=durations,
                           loop=img.info.get("loop", 1), allow_mixed=True,
                           **options)
        else:
            upright = ImageOps.exif_transpose(img)  # fix phone rotation
            picture = normalise(upright)
            picture.save(out, **options)

            # Logos, icons and screenshots can stay pixel-perfect if that
            # also gives a smaller file
            if img.format in ("PNG", "GIF", "BMP", "TIFF", "ICO"):
                exact = io.BytesIO()
                picture.save(exact, **{**options, "lossless": True,
                                       "quality": 100})
                if exact.tell() < out.tell():
                    return exact.getvalue()
    return out.getvalue()


def unique_name(filename, used):
    stem = Path(filename).stem
    name, n = f"{stem}.webp", 2
    while name.lower() in used:
        name, n = f"{stem}_{n}.webp", n + 1
    used.add(name.lower())
    return name


def size(n):
    return f"{n / 1_048_576:.2f} MB" if n >= 1_048_576 else f"{n / 1024:.1f} KB"


DEMO_URL = "https://aiwebcontent.blob.core.windows.net/webpress/"
DEMOS = {  # photographer: file name without extension
    "Aurora Wu": "aurora-wu-o_WT6J29u_o-unsplash",
    "John Towner": "john-towner-3Kv48NS4WUU-unsplash",
    "Kalen Emsley": "kalen-emsley-Bkci_8qcdvQ-unsplash",
    "Luca Bravo": "luca-bravo-zAjdgNXsMeg-unsplash",
    "Luca Micheli": "luca-micheli-ruWkmt3nU58-unsplash",
}


@st.cache_data(ttl=3600, show_spinner=False)
def remote_size(url):
    """Read a file's size without downloading it."""
    with urlopen(Request(url, method="HEAD"), timeout=10) as response:
        return int(response.headers["Content-Length"])


def show_demos():
    st.divider()
    st.subheader("Before and after")
    st.write("Compare the same photos as JPEG and WebP.")
    for photographer, stem in DEMOS.items():
        urls = [f"{DEMO_URL}{stem}.{ext}" for ext in ("jpg", "webp")]
        try:
            sizes = [remote_size(url) for url in urls]
        except Exception:
            sizes = [None, None]  # still show the images

        for column, label, url, n in zip(
                st.columns(2), ("Before (JPEG)", "After (WebP)"), urls, sizes):
            column.image(url, width="stretch")
            column.write(f"**{label}:** {size(n) if n else 'size unavailable'}")
            column.link_button("View full size", url)

        note = f"Photo by {photographer} on Unsplash"
        if all(sizes):
            change = (sizes[1] - sizes[0]) / sizes[0]
            word = "smaller" if change <= 0 else "larger"
            note += f". The WebP file is {abs(change):.0%} {word}."
        st.caption(note)


st.set_page_config(page_title="WebPress", page_icon="🖼️")
st.title("WebPress")
st.write("High-quality WebP images for web apps, PWAs and static sites.")

# A new key gives Streamlit a fresh, empty uploader
st.session_state.setdefault("uploader_key", 0)


def reset():
    st.session_state.uploader_key += 1


files = st.file_uploader("Drop your images here", type=EXTENSIONS,
                         accept_multiple_files=True,
                         max_upload_size=MAX_FILE_MB,
                         key=f"uploader_{st.session_state.uploader_key}")
st.caption(f"JPEG, PNG, GIF, BMP, TIFF, WebP, AVIF, HEIC or ICO. "
           f"Up to {MAX_FILE_MB} MB each.")

if files:
    st.button("Reset", on_click=reset)
    results, used = [], set()
    progress = st.progress(0.0, "Converting")
    for i, file in enumerate(files, 1):
        data = file.getvalue()
        problem = check(data)
        if problem:
            st.error(f"Rejected {file.name}: {problem}.")
            progress.progress(i / len(files), "Converting")
            continue
        try:
            webp = to_webp(data)
            results.append((unique_name(file.name, used), len(data), webp))
        except Exception as e:
            st.error(f"Couldn't convert {file.name}: {e}")
        progress.progress(i / len(files), "Converting")
    progress.empty()

    if results:
        before = sum(r[1] for r in results)
        after = sum(len(r[2]) for r in results)
        st.metric("Total size", size(after),
                  f"{(after - before) / before:+.0%} vs originals",
                  delta_color="inverse")

        if len(results) > 1:
            archive = io.BytesIO()
            with zipfile.ZipFile(archive, "w") as z:
                for name, _, webp in results:
                    z.writestr(name, webp)
            st.download_button("Download all as ZIP", archive.getvalue(),
                               "webp_images.zip", "application/zip",
                               type="primary")

        for i, (name, original, webp) in enumerate(results):
            preview, info = st.columns([1, 3])
            preview.image(webp)
            info.write(f"**{name}**")
            info.caption(f"{size(original)} to {size(len(webp))}")
            info.download_button("Download", webp, name, "image/webp", key=f"dl{i}")

show_demos()

st.divider()
st.caption("Copyright 2026 - Hashim Hilal")
