"""Embed the product images into the concept page as data URIs, so it works as a single artifact file.
Run from the repo root: python3 docs/design-thinking/concept/build.py"""
import base64, pathlib
root = pathlib.Path(__file__).resolve().parents[3]
img = root / "wordpress/betheme-child-whisper/assets/img"
def uri(name, mime):
    return f"data:{mime};base64," + base64.b64encode((img / name).read_bytes()).decode()
src = (pathlib.Path(__file__).parent / "src/whisper-x.html").read_text(encoding="utf-8")
for k, (f, m) in {"{{IMG_X}}": ("whisper-x.webp", "image/webp"), "{{IMG_Y}}": ("whisper-y.webp", "image/webp"),
                  "{{IMG_TX}}": ("whisper-transmitter.webp", "image/webp"), "{{LOGO}}": ("whisper-logo.svg", "image/svg+xml"), "{{LOGO_W}}": ("whisper-logo-white.svg", "image/svg+xml")}.items():
    src = src.replace(k, uri(f, m))
out = pathlib.Path(__file__).parent / "whisper-x-product-page.html"
out.write_text(src, encoding="utf-8")
print(out, len(src), "bytes", "leftover placeholders:", src.count("{{"))
