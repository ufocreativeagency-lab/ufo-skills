---
name: ig-grid-rows
description: Redesign an Instagram profile grid into clean "rows" — every 3 posts in a row form ONE panorama with a title (Real Estate, Events, Clinics…). First analyses the account and proposes its own categories. Use when the user wants to organise, restyle or "fix the look" of their Instagram grid / feed / profile, make matching reel covers, or plan a grid reorder. Made free by UFO Creative (@ufo.ae) × Claude.
---

# IG Grid Rows — by UFO Creative × Claude

Turns a messy Instagram grid into tidy category rows. Each row = 3 posts whose covers join into one
panorama (fanned photo cards + a centred title), on a calm off-white page.

## Phase 1 — Analyse the account FIRST (never assume categories)
Categories are NOT fixed. Every account is different; decide them only from what is actually on it.
1. Get the grid: if a browser tool is available, open the user's public profile (instagram.com/<handle>)
   and read every post; otherwise ask for screenshots of the full grid (scroll top → bottom) plus the
   captions of anything unclear.
2. Build an inventory table, one line per post (position 1 = newest): type (reel / photo / carousel),
   what it shows, client or brand, topic, rough date, views/likes if visible, and whether it is a
   collab owned by another account.
3. Cluster the posts into themes the way a visitor would read the page — by service, client, industry,
   format (podcast, BTS, tutorials), or story. Look for: repeated clients, a signature service, the best-
   performing content, and posts that don't fit anywhere.
4. Propose the rows to the user: for each row a name, why it exists (what it proves to a visitor), the
   3 reels that will carry it (left / middle / right) and the photos for its fan. Also list: the order
   top→down (strongest first), posts to leave as singles or hide/archive, and gaps
   ("you have no row showing X — worth filming"). Give 1–2 alternative splits if the content allows.
5. Wait for the user to approve or edit the categories. Only then design.

Rules for good rows: one clear idea per row; each row needs at least 3 REELS (only reels take a custom
cover — photos and carousels can't); 3–8 rows is plenty; a big client or a famous guest can be its own
"featured" row.

## What you need from the user
- Brand: name, short tagline, website, @handle, optional colours (bg / accent / gold).
- Approval of the Phase-1 categories, and 3–5 good images per row (screenshots of their posts are fine).

## Phase 2 — Design & apply
1. Write `rows.json` (copy `examples/rows.json`): one `brand` block + one entry per row
   (`id`, `label`, `short`, `title`, `subtitle`, `arabic`, `font_size`, `images` relative to the json).
   Long titles → smaller `font_size` (e.g. 62–72px); short → 86–92px.
2. Render (needs `uv`; first run also installs Chromium once):
   ```
   uv run --with playwright python -m playwright install chromium   # once
   uv run --with playwright --with pillow python scripts/render.py rows.json out
   ```
3. Show the user `out/phone-mock.jpg` (all rows stacked like their profile). Iterate on titles,
   photo choice and order until they approve. **Change nothing on the account before they say OK.**
4. Apply (user does it in the Instagram app, or you guide them step by step):
   - Per reel: ⋯ → Edit → **Edit cover** → *Add from camera roll* → pick `<id>-<n>-916.jpg`
     (1 = left, 2 = middle, 3 = right) → open **Profile grid** tab and check the crop → Done.
   - Always use the **-916** files. IG shows covers 9:16 but crops the grid to 3:4; a plain 3:4 cover
     gets ~25% cut off the sides and the panorama breaks. The -916 file pads it so the grid crop is exact.
   - Middle tiles sometimes crop too high (title cut) → in *Profile grid* drag the image down. This
     only works in the app, not on the web.
   - Profile → ⋯ / grid → **Reorder grid** → drag the 3 reels side by side, left→right, one row at a time.
     Rows read top→down, so place the most important category first.
   - Collab reels: only the **owner** account can change the cover. Do those from the owner's account.
5. Screenshot before / after. Instagram can take a few minutes to refresh covers on the web.

## Tips
- One category per row; 3 rows of real work beat 10 rows of filler.
- Keep the newest 1–2 rows for fresh posts; put the designed rows under them.
- Same fonts, same background, one accent dot → the page looks like a brand, not a collage.
