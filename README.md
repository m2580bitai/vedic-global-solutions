# Vedic Global Solutions website

Static site, no dependencies. `build.py` writes it to `docs/`.

- `site.json`: email, phone, WhatsApp number (with country code) and address. The enquiry form needs an email or WhatsApp number to work.
- `content.py`: services, industries and process copy.
- `build.py`: page templates. Run `python3 build.py` after any change.
- `docs/style.css`, `docs/site.js`: styling and behaviour, edited directly.

## Publishing

GitHub Pages serves the `gh-pages` branch, which is a copy of `docs/`. After committing to `main`:

    git push origin main
    git subtree push --prefix=docs origin gh-pages
