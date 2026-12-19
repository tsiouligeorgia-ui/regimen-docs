# Builds the Shelf documentation site: python3 build.py
import html, os

PAGES = [
  ("index", "Overview"),
  ("getting-started", "Getting started"),
  ("theme-settings", "Theme settings"),
  ("sections", "Sections and blocks"),
  ("the-shelf", "The Shelf"),
  ("store-features", "Store features"),
  ("faq", "FAQ"),
  ("support", "Support"),
]

CSS = """
:root{--paper:#EDEBE6;--ink:#2F3325;--muted:#57594C;--line:#CFCCC2;--olive:#4E5742;--band:#E2DFD7}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:300 1.0625rem/1.65 "Noto Sans",system-ui,sans-serif}
a{color:var(--olive);text-underline-offset:3px}
a:focus-visible,summary:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
.skip{position:absolute;left:-999px;top:0;background:var(--ink);color:#fff;padding:8px 12px}
.skip:focus{left:8px;top:8px;z-index:10}
.wrap{display:grid;grid-template-columns:240px minmax(0,1fr);gap:64px;max-width:1120px;margin:0 auto;padding:40px 24px 96px}
header.site{grid-column:1/-1;display:flex;align-items:baseline;gap:16px;padding-bottom:24px;border-bottom:1px solid var(--line)}
header.site strong{font:200 2rem/1 "Noto Serif",Georgia,serif}
header.site span{color:var(--muted)}
nav ul{list-style:none;margin:0;padding:0;position:sticky;top:24px}
nav a{display:block;padding:10px 0;text-decoration:none;color:var(--ink);min-height:44px}
nav a[aria-current=page]{border-bottom:1px solid var(--ink);font-weight:500}
main{min-width:0;max-width:720px}
h1{font:200 clamp(2.5rem,6vw,3.75rem)/1.05 "Noto Serif",Georgia,serif;margin:0 0 24px}
h2{font:300 1.75rem/1.2 "Noto Serif",Georgia,serif;margin:56px 0 12px}
h3{font-weight:500;font-size:1.0625rem;margin:32px 0 6px}
p,ul,ol{margin:0 0 16px}
li{margin-bottom:6px}
table{width:100%;border-collapse:collapse;margin:16px 0 24px;font-size:.9375rem}
th,td{text-align:left;vertical-align:top;padding:10px 12px 10px 0;border-bottom:1px solid var(--line)}
th{font-weight:500}
code{background:var(--band);padding:1px 6px;border-radius:2px;font-size:.9em}
.note{background:var(--band);border-radius:8px;padding:16px 20px;margin:24px 0}
.note p:last-child{margin:0}
details{border-bottom:1px solid var(--line);padding:4px 0}
summary{cursor:pointer;padding:12px 0;font-weight:400;min-height:44px}
footer.site{grid-column:1/-1;border-top:1px solid var(--line);padding-top:24px;color:var(--muted);font-size:.9375rem}
@media (max-width:800px){.wrap{grid-template-columns:minmax(0,1fr);gap:24px}nav ul{position:static;display:flex;flex-wrap:wrap;gap:0 20px}}
"""

def page(slug, title, body):
    nav = "".join(
        '<li><a href="%s"%s>%s</a></li>' % (
            "index.html" if s == "index" else s + ".html",
            ' aria-current="page"' if s == slug else "",
            html.escape(t)) for s, t in PAGES)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title) if title.endswith('documentation') else html.escape(title) + ' · Dresser theme documentation'}</title>
<meta name="description" content="Documentation for Dresser, a Shopify theme for skincare and beauty shops.">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<div class="wrap">
<header class="site"><strong>Dresser</strong><span>Theme documentation</span></header>
<nav aria-label="Documentation"><ul>{nav}</ul></nav>
<main id="content">
<h1>{html.escape(title)}</h1>
{body}
</main>
<footer class="site">Dresser 1.0.0. Need help? See <a href="support.html">Support</a>.</footer>
</div>
</body>
</html>
"""

P = {}

P["index"] = ("Dresser theme documentation", """
<p>Dresser is a Shopify theme for skincare and beauty shops. It is calm and quiet, with large type, plenty of space and soft motion. Its signature feature is <strong>the Shelf</strong>, a routine builder: shoppers pick one product per step of a routine, see the choices line up on a shelf, and add the whole routine to their bag in one tap.</p>
<h2>What you get</h2>
<ul>
<li>The Shelf routine builder, which works on its own page or inside any other page.</li>
<li>A product page built from blocks, with sizes, Shop Pay Installments, pickup availability, subscription options and room for apps.</li>
<li>Collections with filters, sorting and tabs; search with filters and live suggestions.</li>
<li>A cart drawer with a free shipping bar, and a full cart page.</li>
<li>A Custom Liquid section, and pages for contact, about, terms and privacy.</li>
<li>Soft fade-ins and hover effects that switch off for shoppers who prefer reduced motion.</li>
<li>Full control in the theme editor: colours, fonts, every piece of text, image and link.</li>
</ul>
<h2>Where to start</h2>
<ol>
<li><a href="getting-started.html">Getting started</a>: install the theme and set up the basics.</li>
<li><a href="the-shelf.html">The Shelf</a>: set up the routine builder.</li>
<li><a href="store-features.html">Store features</a>: filters, payments, cookies and privacy, pickup and subscriptions.</li>
<li><a href="faq.html">FAQ</a> and <a href="support.html">Support</a> if something does not look right.</li>
</ol>
<div class="note"><p>Dresser works without any third-party app. Everything described here is built into the theme or into Shopify itself.</p></div>
""")

P["getting-started"] = ("Getting started", """
<h2>1. Add the theme</h2>
<p>After you buy Dresser from the Shopify Theme Store, it appears under <strong>Online Store &rarr; Themes</strong> in your Shopify admin. Choose <strong>Customize</strong> to open the theme editor. Your shop does not change until you press <strong>Publish</strong>.</p>
<h2>2. Add your logo, fonts and colours</h2>
<p>In the theme editor, open <strong>Theme settings</strong> (the paintbrush icon). See <a href="theme-settings.html">Theme settings</a> for each option.</p>
<h2>3. Set up your menus</h2>
<p>In Shopify admin, go to <strong>Content &rarr; Menus</strong>. Create a main menu for the header and menus for the footer. Then in the editor, select the header and footer and choose the menu in each one.</p>
<p>To add the routine builder to your main menu, create a page called Routine (see <a href="the-shelf.html">The Shelf</a>) and add it to the menu.</p>
<h2>4. Build your home page</h2>
<p>Open the Home page in the editor. Each part of the page is a section. You can add, remove, reorder and hide them. The sections are listed in <a href="sections.html">Sections and blocks</a>.</p>
<h2>5. Set your free shipping goal</h2>
<p>Under <strong>Theme settings &rarr; Cart</strong>, enter the amount at which shipping becomes free. The bar in the cart drawer, cart page and the Shelf uses it.</p>
<div class="note"><p>This number only controls the message. The real shipping rates are set in Shopify admin under <strong>Settings &rarr; Shipping and delivery</strong>. Keep the two in step.</p></div>
<h2>6. Check payments and checkout</h2>
<p>Add a product to the bag on your live shop and go all the way to checkout. Shop Pay and other quick-pay buttons only appear when your store has Shopify Payments and Shop Pay turned on. See <a href="store-features.html">Store features</a>.</p>
<h2>7. Add your policies</h2>
<p>The terms and privacy pages show the policies you write in <strong>Settings &rarr; Policies</strong>. Dresser provides the layout only. The text is yours.</p>
<h2>Languages</h2>
<p>Dresser is provided in English. To translate it, use Shopify's built-in translation tools under <strong>Settings &rarr; Languages</strong>, or a translation app of your choice.</p>
""")

P["theme-settings"] = ("Theme settings", """
<p>Open the theme editor and choose <strong>Theme settings</strong>. These settings apply to every page.</p>
<table>
<tr><th>Group</th><th>What you can change</th></tr>
<tr><td>Typography</td><td>The heading font and the body font, chosen from Shopify's font library.</td></tr>
<tr><td>Layout</td><td>The widest the page may be, and the side margins on desktop and on phones.</td></tr>
<tr><td>Corners</td><td>How rounded buttons, cards and form fields are.</td></tr>
<tr><td>Cart</td><td>The free shipping goal.</td></tr>
<tr><td>Colours</td><td>The colour schemes. See below.</td></tr>
</table>
<h2>Colour schemes</h2>
<p>A colour scheme is a set of colours: background, text, muted text, lines, button and button text. Dresser comes with six schemes: paper, band, sage, sand, olive and dark. You can edit them or add more.</p>
<p>Every section has a <strong>Color scheme</strong> setting, so you decide which scheme each part of a page uses.</p>
<div class="note"><p>Colour contrast matters. Keep text and background colours far enough apart to read comfortably. A text colour that is too close to its background is hard to read for many people.</p></div>
<h2>Header and footer</h2>
<p>These are edited in their own place at the top and bottom of every page in the editor, not in Theme settings.</p>
""")

P["sections"] = ("Sections and blocks", """
<p>Sections are the building parts of a page. Blocks are the pieces inside a section. All of them are in the theme editor: select <strong>Add section</strong> or <strong>Add block</strong>.</p>
<h2>Home and general pages</h2>
<table>
<tr><th>Section</th><th>What it is for</th></tr>
<tr><td>Hero</td><td>A large image with big text over it. The header can sit transparent over it.</td></tr>
<tr><td>Image banner</td><td>A wide image with a heading and button.</td></tr>
<tr><td>Image with text</td><td>An image beside a heading, text and button. You choose which side the image is on.</td></tr>
<tr><td>Image collage</td><td>Two images with text, a large background word and a button.</td></tr>
<tr><td>Featured products</td><td>A hand-picked row of products, each with a short caption.</td></tr>
<tr><td>Featured product</td><td>One product with its photo, price, size menu and add-to-bag button. It accepts app blocks.</td></tr>
<tr><td>Collections grid</td><td>A grid of your collections.</td></tr>
<tr><td>Cards</td><td>A set of cards with an image, title, text and link.</td></tr>
<tr><td>Questions</td><td>A list of questions and answers that open and close.</td></tr>
<tr><td>Heading and text</td><td>A heading with a paragraph beside it.</td></tr>
<tr><td>Page title</td><td>A large page heading with an intro line.</td></tr>
<tr><td>Contact form</td><td>A contact form with a topic menu and a list of contact details.</td></tr>
<tr><td>Legal page</td><td>The layout for terms and privacy. Blocks pull in your store policies, extra text, and the withdrawal form.</td></tr>
<tr><td>Custom Liquid</td><td>Paste your own Liquid, HTML or app snippet.</td></tr>
<tr><td>Custom section</td><td>A free section that accepts theme blocks (Group, Text) and app blocks.</td></tr>
<tr><td>Routine builder, Routine steps</td><td>See <a href="the-shelf.html">The Shelf</a>.</td></tr>
</table>
<h3>Choosing which part of an image stays in view</h3>
<p>The Hero and Image banner sections have two image settings that help your photo look right on every screen:</p>
<ul>
<li><strong>Focal point:</strong> click the image in the section settings and set the point that must always stay visible, such as a face. Dresser keeps that point in view when the screen shape changes.</li>
<li><strong>Image on phones:</strong> optional. Choose a different photo for screens narrower than 750px. You can set its own focal point too. If you leave it empty, the main image is used.</li>
</ul>
<h3>Darkening a hero image</h3>
<p>If the large text or the header is hard to read on a bright photo, use <strong>Overlay colour</strong> and <strong>Overlay strength</strong> in the Hero section. Strength goes from 0 to 90%. At 0 the overlay is off, which is the default. A dark olive overlay at around 50% works well on most photos.</p>
<h2>Product page</h2>
<p>The product page is made of blocks you can reorder: Title, Price, Description, Variant picker, Buy buttons, Text, Pickup availability, Collapsible row, and app blocks. Buy buttons has two checkboxes: show dynamic checkout buttons, and show Shop Pay Installments.</p>
<h2>Other page types</h2>
<ul>
<li><strong>Collection:</strong> products per page, description, sorting, the filter panel, and one filter shown as tabs. You can add an Image block that appears in the grid after a chosen product.</li>
<li><strong>Search:</strong> filter panel, sorting and results per page.</li>
<li><strong>Cart and cart drawer:</strong> free shipping bar, order note, express checkout buttons, and the link shown when the bag is empty.</li>
<li><strong>Blog and article:</strong> topics, excerpts, dates, authors and images can each be shown or hidden.</li>
<li><strong>404 and password pages:</strong> heading, text, image and button.</li>
<li><strong>Cookies and privacy:</strong> see <a href="store-features.html">Store features</a>.</li>
</ul>
<h2>Header and footer</h2>
<ul>
<li><strong>Header:</strong> logo and width, menu, transparent-over-hero option, account icon.</li>
<li><strong>Footer:</strong> newsletter signup, Follow on Shop button, menu columns (add one Menu block per column), legal menu, withdraw-from-contract link, payment icons, language and country selectors.</li>
</ul>
""")

P["the-shelf"] = ("The Shelf", """
<p>The Shelf lets shoppers build a routine. Each step of the routine has a few products. The shopper picks one product and a size for each step, the choices stand on a shelf, and one button adds everything to the bag.</p>
<h2>Set it up</h2>
<ol>
<li>In Shopify admin, go to <strong>Online Store &rarr; Pages</strong> and create a page called Routine. Set its template to <strong>page.routine</strong>.</li>
<li>Open that page in the theme editor. Select the <strong>Routine builder</strong> section.</li>
<li>Add a <strong>Routine</strong> block for each routine, for example Morning and Evening. With only one routine, the tabs are hidden.</li>
<li>Inside each routine, add a <strong>Step</strong> block for each step, for example Cleanse, Treat, Seal.</li>
<li>For each step, choose the <strong>collection</strong> its products come from, and how many to show (up to three). Mark a step <strong>Optional</strong> if shoppers may skip it.</li>
<li>Add the page to your menu.</li>
</ol>
<p>You can also place the Routine builder section on any other page. The <strong>Routine steps</strong> section is a simple, non-interactive list of steps you can use on the home page.</p>
<h2>Section settings</h2>
<ul>
<li>Heading and intro text, and the heading level.</li>
<li>Colour schemes for the page and for the shelf.</li>
<li>Show or hide the shelf.</li>
<li>Let shoppers copy a link to their routine. The link remembers their choices, so they can share it.</li>
</ul>
<h2>Product images for the shelf</h2>
<p>The shelf looks best when each product has a transparent cut-out image. Without one, the shelf shows the product's normal photo on a card.</p>
<p>Add two optional product metafields in <strong>Settings &rarr; Custom data &rarr; Products</strong>:</p>
<table>
<tr><th>Name</th><th>Namespace and key</th><th>Type</th><th>What to put in</th></tr>
<tr><td>Shelf image</td><td><code>custom.shelf_image</code></td><td>File</td><td>A transparent PNG of the product on its own.</td></tr>
<tr><td>Shelf height</td><td><code>custom.shelf_height</code></td><td>Integer</td><td>The real product height in millimetres. It lets a smaller size look smaller on the shelf.</td></tr>
</table>
<p>Then fill them in on each product page in Shopify admin, under Metafields.</p>
<h2>How shoppers use it</h2>
<ul>
<li>Choosing a product in a step replaces the previous one. Remove empties the step.</li>
<li>Under the shelf they see each step's price, the total and the free shipping bar.</li>
<li>One button adds all chosen products to the bag and opens the cart drawer.</li>
<li>It works with the keyboard, and the total and shipping message are announced to screen readers.</li>
<li>If a size is sold out, shoppers can't pick it. If something goes wrong adding to the bag, a message explains.</li>
</ul>
""")

P["store-features"] = ("Store features", """
<p>Some features need a setting in Shopify admin as well as in the theme. Here is what each one needs.</p>
<h2>Filters on collections and search</h2>
<p>Filters come from Shopify's free <strong>Search &amp; Discovery</strong> app (made by Shopify). Open it in your admin and go to <strong>Filters</strong> to choose what shoppers can filter by, such as availability, price, product type or options. In the theme, each page can show or hide the filter panel. One filter can be shown as tabs on collection pages.</p>
<h2>Predictive search</h2>
<p>Suggestions appear as the shopper types. It needs no setup. Search &amp; Discovery can also add synonyms and boost products if you want.</p>
<h2>Shop Pay, Apple Pay and other quick-pay buttons</h2>
<p>Dynamic checkout buttons appear under Add to bag on product pages, and express buttons in the cart. Shopify shows them only when your store qualifies: Shopify Payments active, Shop Pay turned on in <strong>Settings &rarr; Payments</strong>, and a supported currency and country. Stores that use only other payment providers will not see them. That is Shopify's rule and not a theme setting.</p>
<h2>Shop Pay Installments</h2>
<p>A pay-in-instalments message appears under the buy buttons if your store has Shop Pay Installments and the price qualifies. Turn it off in the Buy buttons block with <strong>Show Shop Pay Installments</strong>.</p>
<h2>Follow on Shop</h2>
<p>The footer can show Shopify's Follow on Shop button. It appears when your store is connected to the Shop app. Shopify sets its colours. Turn it off in the footer settings.</p>
<h2>Pickup availability</h2>
<p>Add the <strong>Pickup availability</strong> block to the product page (it is already on the default product template). It shows where a product can be collected and updates with the chosen size. It needs at least one pickup location in <strong>Settings &rarr; Shipping and delivery &rarr; Local pickup</strong>. Without one, the block stays hidden.</p>
<h2>Subscriptions and selling plans</h2>
<p>If a product has selling plans, the product page shows <strong>One-time purchase</strong> and each plan with its price. The chosen plan is shown in the cart. Plans are created in Shopify admin by Shopify's subscription features or a subscription app.</p>
<h2>Unit prices</h2>
<p>If you give a product a unit price (for example per 100 ml) in the product's price settings, Dresser shows it on product cards, on the product page and in the cart.</p>
<h2>Cookies and privacy</h2>
<p>Dresser does not include its own cookie banner. Use Shopify's: in Shopify admin, go to <strong>Settings &rarr; Customer privacy</strong>, turn on the cookie banner and choose the regions where it should appear. The banner only shows to visitors in those regions, and only until they make a choice. Whether you need a banner, and what it must say, depends on where you sell. Check with a legal adviser.</p>
<h2>Terms, privacy and withdrawal form</h2>
<p>Create the pages in <strong>Online Store &rarr; Pages</strong> and use the templates <strong>page.terms</strong> and <strong>page.privacy</strong>. The text comes from your policies in <strong>Settings &rarr; Policies</strong>. The optional Withdrawal form block sends a message to your store email through Shopify's contact form. Shopify does not email the shopper a confirmation, so reply to them yourself if the law where you sell requires it.</p>
<h2>Custom Liquid and app blocks</h2>
<p>Use the <strong>Custom Liquid</strong> section for your own code. App blocks can be added to the product page, the featured product section and the custom section.</p>
""")

faqs = [
 ("Do I need an app to use Dresser?", "No. Every feature is built into the theme or into Shopify. Filtering uses Shopify's own Search &amp; Discovery app, which is free."),
 ("The Shop Pay button does not show on my product page.", "Shopify shows it only when Shopify Payments is active and Shop Pay is turned on in Settings &rarr; Payments, and the store sells in a supported currency and country. Test stores that use only the Bogus Gateway never show it."),
 ("Checkout does nothing when I click it in the theme editor.", "The editor's preview does not let you leave to checkout. Open the preview link instead, or your live shop, and try there."),
 ("Why is the Shelf showing a card instead of a cut-out?", "The product has no Shelf image. Add a transparent PNG in the <code>custom.shelf_image</code> metafield. See <a href=\"the-shelf.html\">The Shelf</a>."),
 ("My filters do not show.", "Set them up in the Search &amp; Discovery app under Filters. Also check that <strong>Show filter panel</strong> is ticked in the section."),
 ("The free shipping bar says one thing, but checkout charges shipping.", "The bar uses the goal number in Theme settings &rarr; Cart. Your real shipping rates live in Settings &rarr; Shipping and delivery. Make the two match."),
 ("I do not see a cookie banner.", "Dresser uses Shopify's own banner. Turn it on in Settings &rarr; Customer privacy and add the regions where it should show. The banner only appears to visitors in those regions, and only until they choose."),
 ("Can I change the fonts?", "Yes, in Theme settings &rarr; Typography, from Shopify's font library."),
 ("Can I translate the theme?", "Yes. Use Shopify's translation tools under Settings &rarr; Languages, or a translation app."),
 ("The page content fades in slowly or not at all.", "Soft fade-ins turn off for shoppers who set their device to reduce motion. If a section stays empty for everyone, contact support with the page link."),
 ("How do I get help?", "See <a href=\"support.html\">Support</a>."),
]
P["faq"] = ("Frequently asked questions", "".join(
    "<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in faqs))

P["support"] = ("Support", """
<h2>Contact</h2>
<p><a href="https://form.jotform.com/263504167669365">Open the support form</a>. Include your store address, what you expected, and what happened.</p>
<h2>What to include</h2>
<ul>
<li>Your store address (the <code>.myshopify.com</code> one is fine).</li>
<li>What you expected, and what happened instead.</li>
<li>The link of the page, and screenshots if you can.</li>
</ul>
<h2>Support policy</h2>
<ul>
<li>We reply to every request within <strong>two business days</strong>, Monday to Friday.</li>
<li><strong>Covered:</strong> problems with how Dresser works, setup questions about the theme's own settings, and bugs.</li>
<li><strong>Not covered:</strong> custom changes to the code, setting up apps, and issues caused by third-party apps. We can still point you in the right direction.</li>
<li>We will never ask for your Shopify password. If we need access to your store, you will give it through Shopify's collaborator access.</li>
</ul>
<h2>Updates</h2>
<p>Dresser updates arrive through the Shopify admin. A new version is announced on the theme's page in the Theme Store.</p>
""")

open("style.css", "w").write(CSS.strip() + "\n")
for slug, (title, body) in P.items():
    open(slug + ".html", "w").write(page(slug, title, body))
print("built", len(P), "pages")
