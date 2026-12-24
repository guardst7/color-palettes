"""Browse the neighboring palette library using Python's standard library."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote, urlsplit
import json
import webbrowser

ROOT = Path(__file__).resolve().parent
IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif"}


def asset_url(path):
    return quote(path.relative_to(ROOT).as_posix())


def catalog():
    palettes = []
    warnings = []
    for folder in sorted((ROOT / "palettes").iterdir()):
        tokens = folder / "tokens.json"
        if not tokens.is_file():
            continue
        try:
            data = json.loads(tokens.read_text(encoding="utf-8-sig"))
            examples = folder / "examples"
            shots = [
                {"name": image.name, "url": asset_url(image)}
                for image in sorted(examples.iterdir())
                if image.is_file() and image.suffix.lower() in IMAGE_TYPES
            ] if examples.is_dir() else []
            sheet = folder / "swatches.png"
            palettes.append({"id": folder.name, "tokens": data, "examples": shots,
                             "sheet": asset_url(sheet) if sheet.is_file() else None})
        except (ValueError, OSError) as error:
            warnings.append(f"{folder.name}: {error}")
    return {"palettes": palettes, "warnings": warnings}


class GalleryHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path != "/catalog.json":
            return super().do_GET()
        try:
            body = json.dumps(catalog(), ensure_ascii=False).encode("utf-8")
        except OSError as error:
            self.send_error(500, str(error))
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    handler = partial(GalleryHandler, directory=str(ROOT))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        url = f"http://127.0.0.1:{server.server_port}/index.html"
        print(f"Palette gallery is open at {url}\nClose this window to stop the gallery.", flush=True)
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
