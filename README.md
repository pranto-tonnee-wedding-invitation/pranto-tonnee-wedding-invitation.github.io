# প্রান্ত ও তন্নী — বিবাহোত্তর সংবর্ধনা

Wedding reception invitation site for Pranto & Tonnee (Saturday, 9 January 2027, 6 PM, The Cafe Rio, Gulshan-1, Dhaka).

**Live:** https://pranto-tonnee-wedding-invitation.github.io/ (GitHub Pages serves the `main` branch)

It's a plain static site with no build step and no frameworks: `index.html`, `assets/css/style.css` and `assets/js/main.js`.

## Common edits

| What | Where |
|---|---|
| Any text (names, wording) | `index.html`. All visible text is written there in Bangla |
| WhatsApp number that receives RSVPs | `PHONE` at the top of `assets/js/main.js` |
| Event date/time for the countdown | `EVENT` at the top of `assets/js/main.js` |
| Couple illustration | `assets/images/couple.webp` (2400 px wide) and `couple-1400.webp` (phones) |
| Link preview image (WhatsApp/Facebook) | `assets/images/og-couple.jpg` (1200×630, couple centred so WhatsApp’s square crop shows them) |
| Background music (optional) | Add `assets/audio/song.mp3`. A music button appears automatically |

## Opening gate

The palace, doors, paper texture and Bismillah calligraphy (`assets/images/gate-*.webp`, `bismillah.webp`) come from a friend's earlier invitation site (kaziandzara.com). The doorway sits at `left:45% top:58.173% width:10% height:30.769%` of the palace image (see `.light, .doors` in `style.css`).
