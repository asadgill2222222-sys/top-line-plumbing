# Top Line Plumbing Services

This static site covers leaks and pipe repairs, taps, showers and toilets, and drains and blockages in Al Rashidiya 1, Ajman.

## Pages

| Page | File |
| --- | --- |
| Home | `index.html` |
| Services | `services.html` |
| Leaks & pipe repairs | `services/leaks-pipes.html` |
| Taps, showers & toilets | `services/taps-showers-toilets.html` |
| Drains & blockages | `services/drains-blockages.html` |
| How we work | `how-we-work.html` |
| Before we visit | `before-we-visit.html` |
| Plumbing notes | `plumbing-notes.html` |
| About | `about.html` |
| FAQ & booking | `faq.html` |
| Contact | `contact.html` |

## Deploy on Vercel

Import the repository root with the **Other** framework preset. Leave the install and build commands empty and set the output directory to `.`. Vercel serves the files directly. The home URL ends in `/`, and other page URLs keep their `.html` extension. Missing paths use `404.html`, which has `noindex` and stays out of the sitemap.

The site origin is `https://top-line-plumbing.vercel.app`. To switch domains, replace the example below with the new HTTP or HTTPS origin, run the command from the project root and redeploy.

```sh
node scripts/set-site-url.mjs https://real-domain
```

The script reads the home canonical URL and updates canonical links, social previews, `sitemap.xml`, `robots.txt` and this README. Running it again with the same origin leaves all files untouched.

## Mobile loading

Each photograph uses responsive WebP files with `srcset`, `sizes`, `width` and `height`. Each hero image and its matching responsive preload use `fetchpriority="high"`. Below the hero, images use `loading="lazy"` and `decoding="async"`.

The single stylesheet, `site.css`, uses self-hosted WOFF2 fonts with `font-display: swap`. Pages preload the two files used in the header and opening text. The browser defers `site.js` until it has parsed the page.

## Verification

Local QA uses Chrome, Hallmark, Node.js with the shared QA dependencies, and Python with Pillow and NumPy. Run these checks from the project root.

```sh
node qa/sloplint.mjs
node qa/check.mjs
node qa/hero-contrast.mjs
node qa/hero-brightness.mjs
python3 qa/contrast.py
node qa/lh.mjs
```

The mobile Lighthouse results appear in `lighthouse-summary.md` with one JSON report per content page in `lighthouse/`. The QA scripts and reports stay out of the deployment.

## Contact and images

The owner still needs to confirm **050 271 9952** for WhatsApp. The Google rating was not read live, so the closing section shows no star rating and links to “Read our reviews on Google”.

The images are “Style inspiration”. They illustrate fittings and repairs and do not show the client’s work.
