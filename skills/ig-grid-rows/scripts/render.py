"""Instagram grid rows: one row (3 posts) = one panorama.
Usage:  uv run --with playwright --with pillow python scripts/render.py rows.json [out_dir]
        (first time only:  uv run --with playwright python -m playwright install chromium)
For every row in rows.json it writes:
  <id>-panorama.png        3240x1440 full row
  <id>-1|2|3.jpg           1080x1440 (3:4) tiles, 1 = LEFT
  <id>-1|2|3-916.jpg       1080x1920 (9:16) = the 3:4 tile centered on the background colour.
                           USE THESE as reel covers: IG shows a 9:16 cover in the reel and crops the grid to 3:4,
                           so the panorama stays perfect. (A plain 3:4 cover gets side-cropped ~25%.)
  phone-mock.jpg           all rows stacked like the profile grid, to check before touching the account."""
import asyncio, json, sys, pathlib
from playwright.async_api import async_playwright
from PIL import Image

SK = pathlib.Path(__file__).resolve().parent.parent

async def main(cfg_path, out):
    cfg_path = pathlib.Path(cfg_path).resolve(); cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    out = pathlib.Path(out).resolve(); out.mkdir(parents=True, exist_ok=True)
    bg = (cfg["brand"].get("colors") or {}).get("bg", "#fbfaf7")
    async with async_playwright() as p:
        try: br = await p.chromium.launch(channel="chrome")
        except Exception: br = await p.chromium.launch()
        pg = await br.new_page(viewport={"width": 3240, "height": 1440})
        panos = []
        for row in cfg["rows"]:
            row = dict(row); row["images"] = [(cfg_path.parent / i).resolve().as_uri() for i in row["images"]]
            await pg.add_init_script(f"window.CFG={json.dumps({'brand': cfg['brand'], 'row': row})}")
            await pg.goto((SK / "templates/row.html").as_uri()); await pg.evaluate("window.ready"); await pg.wait_for_timeout(400)
            pano = out / f"{row['id']}-panorama.png"; await pg.screenshot(path=str(pano)); panos.append(pano)
            im = Image.open(pano).convert("RGB")
            for i in range(3):
                tile = im.crop((i * 1080, 0, (i + 1) * 1080, 1440)); tile.save(out / f"{row['id']}-{i+1}.jpg", quality=93)
                c = Image.new("RGB", (1080, 1920), bg); c.paste(tile, (0, 240)); c.save(out / f"{row['id']}-{i+1}-916.jpg", quality=93)
            print("row", row["id"], "done")
            await pg.close(); pg = await br.new_page(viewport={"width": 3240, "height": 1440})
        await br.close()
    gap = 4; W = 3 * 360 + 2 * gap
    mock = Image.new("RGB", (W, len(panos) * (480 + gap)), "white")
    for j, pth in enumerate(panos):
        im = Image.open(pth).convert("RGB").resize((1080, 480))
        for i in range(3): mock.paste(im.crop((i * 360, 0, (i + 1) * 360, 480)), (i * (360 + gap), j * (480 + gap)))
    mock.save(out / "phone-mock.jpg", quality=90); print("preview:", out / "phone-mock.jpg")

asyncio.run(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "out"))
