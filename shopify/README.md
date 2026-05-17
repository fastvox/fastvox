# COZE — Shopify Landing Page

A conversion-tuned, mobile-first Shopify landing page for selling oversized blanket hoodies to TikTok traffic.

## Page structure

The page follows the structure you specified, in this exact order:

1. **Urgency banner** — `sections/coze-urgency-banner.liquid`
   Daily-resetting countdown + 50% off claim. Always above the fold.

2. **Hook + value proposition (hero)** — `sections/coze-hook.liquid`
   Punchy hook headline ("Wear your *couch.*"), promise-of-value paragraph immediately under it, primary CTA with border-beam animation, trust meta (rating, shipping, guarantee), press strip.

3. **Value proposition, in detail** — `sections/coze-value-details.liquid`
   Three cards: softness (550gsm fleece), fit (one-size, drapes 5'0"–6'5"), durability (200+ wash cycles). Each card has icon, headline, body, stat. Hover-lift, cursor-proximity sheen, icon micro-animation.

4. **Proof** — `sections/coze-proof.liquid`
   Stats strip (50k+ shipped, 4.9★, 84M TikTok views, 97% buy-again) → three verified reviews → 6-tile UGC grid (`#cozeoutfit`).

5. **CTA** — `sections/coze-cta.liquid`
   Bordered card with rotating glow, anchored price (`$59` strike-thru `$118`), border-beam button, trust bullets, low-stock urgency line, sticky mobile buy bar.

## Interaction details

| Effect | Where | How |
|---|---|---|
| Button cursor-following glow | All `.coze-btn` | `pointermove` updates `--mx/--my`, radial gradient inside the button |
| Border beam | Primary CTAs (`.coze-btn--beam`) | Animated `conic-gradient` mask, 4s loop |
| Cards lift on hover | `.coze-card`, `.coze-review` | `translateY(-6px)` + border-highlight + shadow |
| Icon animation on hover | `.coze-card-icon` | Rotates `-8deg` + scales `1.08` |
| Cursor-proximity lift (subtle) | `.coze-card` | JS tracks distance to each card; cards within 240px lift up to 3px proportionally. No mouse circle / cursor trail. |
| Scroll reveal | `.coze-reveal` | `IntersectionObserver` fades + translates in |
| Sticky mobile buy bar | `<= 760px` | Appears once hero CTA scrolls off-screen |
| Daily countdown | `[data-coze-countdown]` | Resets at local midnight |
| `prefers-reduced-motion` | All | Animations disabled |

## Install on Shopify

```
shopify
├── assets/
│   ├── coze.css
│   └── coze.js
├── snippets/
│   ├── coze-icon.liquid
│   └── coze-stars.liquid
├── sections/
│   ├── coze-urgency-banner.liquid
│   ├── coze-hook.liquid
│   ├── coze-value-details.liquid
│   ├── coze-proof.liquid
│   └── coze-cta.liquid
└── templates/
    └── page.coze-landing.json
```

### Option A — Shopify CLI (recommended)

```bash
npm i -g @shopify/cli @shopify/theme
shopify theme dev --store your-store.myshopify.com
# In another terminal:
shopify theme push --only \
  assets/coze.css \
  assets/coze.js \
  snippets/coze-icon.liquid \
  snippets/coze-stars.liquid \
  sections/coze-urgency-banner.liquid \
  sections/coze-hook.liquid \
  sections/coze-value-details.liquid \
  sections/coze-proof.liquid \
  sections/coze-cta.liquid \
  templates/page.coze-landing.json
```

### Option B — Admin upload (no CLI)

1. **Online Store → Themes → … → Edit code** on your live theme.
2. Drop each file into the matching folder via "Add a new asset / section / snippet / template".
3. **Online Store → Pages → Add page**. Title it "COZE Landing". On the right, **Theme template → coze-landing**. Save.
4. Set this page as your homepage: **Online Store → Preferences → Homepage** (or use the page URL as your TikTok-bio link).

### Wiring up the product

In each section's theme-editor settings (or directly in `page.coze-landing.json`), set the **Featured product** picker to your hoodie. Price, compare-at, and Buy URL will auto-populate. If you leave it blank, the section falls back to the `$59` / `$118` text overrides.

For a true one-click flow from TikTok, point the CTAs at `/cart/add?id=<VARIANT_ID>&return_to=/checkout` instead of the product page — set the **Buy URL** override on the hook and CTA sections.

## Managing the store with Claude Code / Shopify AI toolkit

This theme is plain Liquid + a JSON template, so it works with:

- **Shopify Magic / Sidekick** in the admin (it'll edit copy, prices, blocks via the standard schema).
- **Shopify MCP server** (`@shopify/dev-mcp`) — point Claude Code at it and you can ask things like *"raise the hero price to $69 and update the CTA save line"* or *"add a fourth review block"*. All editable settings are exposed in the section schemas at the bottom of each `.liquid` file.

## Preview locally

```bash
cd shopify
python3 -m http.server 8000
# open http://localhost:8000/preview.html
```

`preview.html` mirrors the design with the Liquid stripped out — use it to iterate on copy and visuals before pushing to Shopify.

## What you still need to add

- **Hero image** (4:5 ratio, ~1200×1500 min) — set on the Hook section.
- **UGC photos** (6 of them, 1:1) — set as block images on the Proof section.
- **Product** — link a Shopify product to the Hook and CTA sections so price/compare-at flow through.
- **Open Graph / favicon** in your `layout/theme.liquid` if you want polished TikTok link previews.
