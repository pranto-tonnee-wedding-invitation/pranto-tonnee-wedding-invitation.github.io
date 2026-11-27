# প্রান্ত ও তন্নী — বিবাহোত্তর সংবর্ধনা

Wedding reception invitation site for Pranto & Tonnee (Saturday, 9 January 2027, 6 PM, The Cafe Rio, Gulshan-1, Dhaka).

**Live:** https://pranto-tonnee.github.io/pranto-tonnee/ (GitHub Pages serves the `main` branch)

It's a plain static site with no build step and no frameworks: `index.html`, `assets/css/style.css` and `assets/js/main.js`.

## Common edits

| What | Where |
|---|---|
| Any text (names, wording) | `index.html`. All visible text is written there in Bangla |
| WhatsApp number that receives RSVPs | `PHONE` at the top of `assets/js/main.js` |
| Event date/time for the countdown | `EVENT` at the top of `assets/js/main.js` |
| Couple illustration | `assets/images/couple.webp` (2400 px wide) and `couple-1400.webp` (phones) |
| Link preview image (WhatsApp/Facebook) | `assets/images/og-image.jpg` (1200×630) |
| Background music (optional) | Add `assets/audio/song.mp3`. A music button appears automatically |

## Opening gate artwork

The watercolor palace and doors are generated from code in `_source/gate/`:

```bash
cd _source/gate
python3 gen_gate.py        # writes palace.svg, door-l.svg, door-r.svg
node render_gate.mjs       # renders them with headless Chrome (google-chrome-stable)
python3 to_webp.py         # writes assets/images/palace.webp, door-l.webp, door-r.webp
```

If you move the doorway in `gen_gate.py`, update the matching percentages in `.light, .doors` and `.portal` (`transform-origin`) in `style.css`.
