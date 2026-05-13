# SharkWrap™ — TikTok Landing Page

A one-page, mobile-first, conversion-optimised landing page for selling oversized blanket hoodies. Designed to receive TikTok traffic and funnel it straight to a Shopify checkout.

## Page structure

1. **Hook + Value Proposition** (above the fold) — bold headline, primary CTA, trust line.
2. **Value Proposition in detail** — 3 benefit cards (softness, fit, durability).
3. **Proof** — stats row + 3 reviews + "as seen on" line.
4. **Final CTA** — price, guarantee, big checkout button.

## Interactions implemented

- Buttons: animated **border-beam + glow** on hover, magnetic cursor pull.
- Cards: lift on hover + border-beam outline.
- Icons: rotate + scale on hover only.
- **Cursor-proximity tilt** on the hero and cards (no cursor ring or follower — just subtle response).
- Reveal-on-scroll for cards/reviews.
- Sticky scrolling announcement bar.
- Reduced-motion + touch device respect.

## Connecting to Shopify Starter

Shopify Starter doesn't include a full online store — but it gives you **shareable product links** and **Buy Buttons** that route to a hosted checkout. Two options:

### Option A — Permalink to cart (easiest)
1. In Shopify admin → Products → your hoodie, copy the variant ID.
2. Replace the `href` of every `.btn--primary` and the nav `.nav__cta` in `index.html` with:

   ```
   https://YOUR-STORE.myshopify.com/cart/VARIANT_ID:1
   ```

   Example: `https://sharkwrap.myshopify.com/cart/44123456789:1`

   This adds the product and drops the user on Shopify's checkout.

3. Search `YOUR-SHOPIFY-CHECKOUT-LINK` in `index.html` and replace.

### Option B — Buy Button (embedded checkout)
1. Shopify admin → Sales channels → **Buy Button** → create a product Buy Button.
2. Copy the embed snippet, paste it before `</body>` in `index.html` where the CTA should render, and remove the existing `<a class="btn ...">` for that section.

## Hosting

This is a static site (3 files). Drop the folder into:
- **Vercel** — `vercel deploy` (free).
- **Netlify** — drag and drop the folder at netlify.com/drop (free).
- **Cloudflare Pages** — connect this repo (free).

Point your domain at the host, then use that domain as the link in your TikTok bio / video CTAs.

## Asset to add

- `hero.jpg` — replace with a clean lifestyle shot of the hoodie (recommended 1200×1500, < 250KB, WebP if possible). The page already references this filename.

## Notes on the Shopify AI toolkit

The Shopify AI/storefront MCP isn't connected to this session, so I can't push products, themes or settings into your Shopify admin directly from here. Once you install the Shopify MCP locally in Claude Code, you can have Claude manage product copy, variants, prices, and analytics through that same MCP — and the checkout links above still point to whatever you publish.
