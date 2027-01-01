# Greater Kruger Field Library

A static website (no server, no build step on GitHub) for researched articles on the animals,
plants, diseases and night sky of the Greater Kruger and Sabi Sand. It works on phones,
tablets and computers, has a side menu, a search box on every page, and an "Ask a question"
button on every page.

Right now it is the **framework**: a home page, a menu of 8 categories and their sub-groups,
and one placeholder page for each of the 1,020 entries on the species list. Each placeholder
becomes a full article when its content file is added.

## Put it online (GitHub Pages, free)

1. On github.com, create a new repository (for example `kruger-library`). Public repositories
   get GitHub Pages on the free plan.
2. Upload **everything in this folder**, including the hidden `.github` folder and the
   `.nojekyll` file. The easiest way is GitHub Desktop, or `git add . && git commit && git push`
   from a terminal. Dragging files into the web page works for small uploads, but it is awkward
   with this many files and can skip hidden folders.
3. In the repository go to **Settings > Pages**. Under "Build and deployment" choose
   **Deploy from a branch**, branch `main`, folder `/ (root)`, and save.
4. After a minute or two the site is at `https://YOUR-NAME.github.io/REPO-NAME/`.

All links are relative, so the site works at that address or from a custom domain.

## Make the question button send questions to you

The button opens a pre-filled **GitHub issue** in your repository. The site finds the repository
itself when it is hosted at `OWNER.github.io/REPO`. If you use a custom domain, open
`assets/js/config.js` and set `repo: "OWNER/REPO"`.

- The person asking needs a free GitHub account to press the final "Submit new issue" button.
- Questions arrive as issues with the label `question`. They are **not** sent to Claude
  automatically. Bring them to a Claude session (or paste the issue link) and ask for them to be
  researched.
- Until the repository is set, the dialog offers "Copy question" instead.

## Add an article

1. Write the article as an HTML fragment and save it as `content/<category>/<species-slug>.html`
   (for example `content/mammals/hippopotamus.html`). See `content/README.md` for the format.
2. Put its diagrams in `assets/img/`.
3. Run `python3 tools/build_site.py` (Python 3 only, no packages to install).
4. Upload the changed files. The entry's "in preparation" page is replaced by the article, the
   menu dots turn on, the category progress bars update, and it becomes searchable.

Category ids are `mammals`, `birds`, `reptiles`, `amphibians`, `fish`, `arthropods`, `plants`
and `diseases`. The slug of every entry is in `data/taxonomy.json`.

## Add an answered question to the Q&A

Add an entry to `data/qa.json`, then rebuild:

```json
{"id": "why-do-hippos-call", "question": "Why do hippos make their distinct call?",
 "date": "2027-01-15", "species": ["hippopotamus"], "cats": [],
 "answer_html": "<p>...</p>", "sources": [{"title": "...", "url": "https://..."}]}
```

It then appears in the Q&A menu, on the page of every species listed in `species`, and on the
category page for every id in `cats`.

## Files

| Path | What it is |
| --- | --- |
| `index.html`, `species/`, `qa/`, `digests/`, `sky/`, `about/`, `search/`, `404.html` | Generated pages (do not edit by hand) |
| `data/taxonomy.json` | The species list: categories, sub-groups, species |
| `data/site.json`, `data/digests.json`, `data/qa.json` | Site text, digest archive, answered questions |
| `content/` | Article fragments |
| `tools/build_site.py` | Builds every page and the search data |
| `assets/` | Styles, scripts, images |

## Notes on the species list

The list was transcribed from the uploaded field-guide pages. Bird number 344 is missing in the
source, so 346 birds appear. Groupings inside a category (for example the bird and arthropod
groups) are reading aids chosen for this site; the list itself had none. Scientific names and
spellings are kept as listed and are checked when each article is researched.
