# Minimal research portfolio

A lightweight research homepage: right-aligned profile photo, narrow text column, research, projects, dated research notes, and CV. No frontend framework. The sample content is fictional/illustrative, not a claim about your credentials.

## Customize

- `site.json`: name, bio, contact links. `research.intro` (Markdown) is the overview at the top of the Research page; `research.papers` and `research.talks` are listed below it (the first three papers also appear on the homepage). Give an entry a `url` to make its title link to the paper. Projects are hidden; set `show_projects` to `true` to bring back the Projects page.
- `assets/profile.svg`: placeholder portrait. Put your photo (e.g. `profile.jpg`) in `assets/` and change the `photo` field in `site.json`.
- `content/notes/`: one Markdown file per note. Name it `YYYY-MM-DD-short-title.md`; the first line must be `# Your title`. The five newest notes appear on the homepage.
- `content/cv.md`: editable text CV. Alternatively, place your real PDF at `assets/cv.pdf` and it will be embedded on the CV page, with a download link. No PDF is included.
- `assets/style.css`: colors, spacing, typography and responsive design.

## Write mathematics

Markdown links: `[Paper title](https://arxiv.org/abs/1706.03762)`.
Inline TeX: `$x_i^2$`.

Display TeX (put delimiters on their own lines):

```markdown
$$
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
$$
```

MathJax renders mathematics in the browser. It loads from a CDN, so an internet connection is required for typesetting. The rest of the site is ordinary static HTML/CSS.

## Preview and rebuild

The generated site is already in `docs/`. Open `docs/index.html` to preview it immediately. To rebuild after editing source files, install Python 3.10+ and run from the repository root:

```sh
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --directory docs
```

Visit http://localhost:8000. The build replaces `docs/`; edit the source files, not generated pages.

## Publish with GitHub Pages

1. Create a GitHub repository (e.g. `yourusername.github.io` for a personal site).
2. Upload all files, including hidden files and the `docs/` directory, or use Git to push the folder contents.
3. In the repository, go to Settings → Pages → Build and deployment, choose **Deploy from a branch**, select your default branch and `/docs`, then Save.
4. After updating the source, run `python build.py` and commit the updated `docs/` files as well. GitHub Pages publishes those static files directly; there is no Jekyll build.

No custom domain or paid hosting is required. MathJax is the only runtime external library.
