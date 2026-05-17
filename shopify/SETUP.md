# COZE — 5-Minute Setup

After you push the files to your store, here's everything you need to do in the Shopify admin. Should take ~5 minutes.

## 1. Add your hoodie as a product (2 min)

Shopify admin → **Products → Add product**

- **Title:** `COZE Blanket Hoodie` (or whatever you want)
- **Description:** anything — the landing page barely uses it
- **Media:** upload **at least one** product photo (this becomes your hero image automatically if you don't set one separately)
- **Pricing:**
  - Price: `59.00`
  - Compare-at price: `118.00` (this is what creates the "$118 → $59" strikethrough)
- **Variants → Add options like Size → Done**
  - Option name: `Size`
  - Values: `S, M, L, XL, XXL` (or whatever you carry)
  - Hit Save — Shopify creates one variant per size automatically
- **Inventory:** uncheck "track quantity" for now if you just want to test, or add real stock per size
- **Status:** `Active`
- Save

That's it. The landing page **auto-picks the first product in your store** so you don't need to "link" it anywhere — it just shows up.

## 2. Create the landing page (30 sec)

**Online Store → Pages → Add page**

- **Title:** `COZE`
- **Content:** leave blank
- **Theme template** (right sidebar, under Online store): pick **coze-landing**
- Save

## 3. View it

Open: `https://blackmerestudios.myshopify.com/pages/coze`

You should see:
- 50% OFF banner at top with a live countdown
- "Wear your couch." hero with your product image, your real price, and a size picker
- Three feature cards
- Stats + reviews + UGC grid
- FAQ accordion
- Big final CTA card

The Horizon theme's header/footer are auto-hidden on this template so it's a clean takeover.

## 4. Make it the page TikTok users land on

Two options:

**Option A — keep your homepage normal, link directly:**
Use `https://blackmerestudios.myshopify.com/pages/coze` as your TikTok-bio link / in your ads.

**Option B — make it your homepage:**
**Online Store → Themes → Customize** → top dropdown → switch to **Pages → COZE** → save as your default landing... actually for true homepage replacement, the simplest move is to use Option A (a dedicated page URL). TikTok traffic should hit the dedicated funnel page, not your main site.

## 5. Customize without code

In **Online Store → Themes → Customize** → top template selector → **Pages → COZE**, you can:

- Edit every headline and paragraph
- Swap reviews
- Upload hero image (or it uses your product photo)
- Upload 6 UGC photos for the grid
- Edit FAQ Q&As
- Adjust the price-anchor text
- Change "37 left in stock" number
- Toggle the press strip
- Toggle one-click checkout (on by default → clicking Buy goes straight to Shopify checkout, skipping the cart)

Everything is editable. No code.

## Things you should change before launch

Most of these are placeholder for demo — replace with reality before driving TikTok traffic:

- [ ] Upload 1 hero image (4:5 ratio, your hoodie on a person)
- [ ] Upload 6 UGC photos (1:1, screenshots from TikTok work great)
- [ ] Swap the three reviews for real ones (or keep — they're vivid)
- [ ] Update review count from `12,847` to your real number
- [ ] Update stats: hoodies shipped, TikTok views, buy-again rate
- [ ] Update "Only 37 left" with a number that's actually true
- [ ] Update the "As seen on" press list (or hide via toggle)

## Can Claude run your whole store?

Honest answer: **not from this remote session.** This Claude can only edit files in your GitHub repo and push them to Shopify via the code you push.

For Claude to manage **products, orders, inventory** directly, you have two options:

1. **Shopify Magic / Sidekick** (built into your admin, free) — there's an AI button in the bottom-right of every Shopify admin page. It can edit products, write descriptions, run promotions, answer questions about your store.

2. **Claude Code on your computer with the Shopify MCP server** — install once, then Claude can read/write your store data:
   ```bash
   npm install -g @shopify/dev-mcp
   claude mcp add shopify-dev -- @shopify/dev-mcp
   ```
   Then ask Claude things like "add a product called X with these variants" or "what was my last 7 days of revenue".

For now, do step 1 (add the product manually — takes 2 min) and the landing page does the rest.
