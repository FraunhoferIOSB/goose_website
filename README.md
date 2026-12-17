# GOOSE website

Source of [goose-dataset.de](https://goose-dataset.de): the landing page (`src/`) and the documentation (`docs/`, built with MkDocs).

## Local development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

./build.sh                                  # writes the complete site to _site/
python3 -m http.server 8080 -d _site        # http://localhost:8080
```

While writing docs, `mkdocs serve` gives a live preview of the documentation alone.

After changing classes in the landing page, rebuild the stylesheet:

```bash
npm install
npx tailwindcss -i ./src/css/styles.css -o ./src/css/tailwind.css --watch
```

## Deployment

Every push to `main` builds the site and publishes it to GitHub Pages (`.github/workflows/deploy.yml`). Pull requests are built but not published. In the repository settings, *Pages → Source* must be set to *GitHub Actions*.

## Large files

Dataset archives, example bagfiles and pretrained weights are not in this repository. They are served from a separate storage server (`https://storage.goose-dataset.de`), and the docs link to them as `{{ storage_url }}/<file>`. The base URL is set once, as `extra.storage_url` in `mkdocs.yml`.

Expected layout on the storage server:

```
<storage_url>/goose_{2d,3d}_{train,val,test}.zip
<storage_url>/gooseEx_{2d,3d}_{train,val,test}.zip
<storage_url>/challenge_labels_2d.zip
<storage_url>/{mucar,alice}_example_bagfile.zip
<storage_url>/models/{ppliteseg,ddrnet}_{class,category}_512.pth
```

To publish a new file (e.g. new model weights), upload it to the storage server and add a `{{ storage_url }}/...` link in the docs.

## Credits

The landing page is based on a template by Inovatik (MIT license) and uses Tailwind CSS, jQuery, jQuery Easing, Magnific Popup, Swiper and Font Awesome.

All third-party assets are served from this repository, so the site makes no requests to external servers: Open Sans (SIL OFL 1.1, `src/fonts/open-sans/`), Font Awesome Free 6.4.2 (`src/vendor/fontawesome-6.4.2/`) and highlight.js 11.8.0 (BSD-3-Clause, `docs/js/`). Keep it that way when adding assets; the data protection page states it.
