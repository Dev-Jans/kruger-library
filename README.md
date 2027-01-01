# Greater Kruger Field Library

A static website (no server, no build step on GitHub) for researched articles on the animals,
plants, diseases and astronomy of the Greater Kruger and Sabi Sand. It works on phones,
tablets and computers, has a side menu, a search box on every page, and an "Ask a question"
button on every page.

It has a home page, 9 category pages with an interactive tree and groups, one page for each of the
1,020 entries on the species list, and one shared page (`species/record.html`) that shows any of the other
8,385 South African animals on the trees. A placeholder becomes a full article when its content file is added.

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

## Questions and article queries

- **?** on every section asks a follow-up question. **Query** reports something that looks wrong.
- **Research this species**, on every species page, asks for a full article, with nothing to fill in. **Ask a question** is for one specific question.
- All of them open a pre-filled **GitHub issue** here. The person asking needs a free GitHub account and presses the final button.
  The owner can skip that step: `connect/index.html` stores a GitHub key (Issues only, this repository only) in his own browser, and requests are then sent
  from the page through the GitHub API. The key is never part of the site. Revoke it on GitHub if a device is lost.
- Claude lists them with `python3 tools/inbox.py`, researches them, and adds each answer or article, as
  set out in `CLAUDE.md`. Claude works on the owner's own issues at once. To let Claude answer someone else's, add the
  label `approved` to that issue.

## Add an article

1. Write the article as an HTML fragment and save it as `content/<category>/<species-slug>.html`
   (for example `content/mammals/hippopotamus.html`). See `content/README.md` for the format.
2. Put its diagrams in `assets/img/`.
3. Run `python3 tools/build_site.py` (Python 3 only, no packages to install).
4. Upload the changed files. The entry's "in preparation" page is replaced by the article, the
   tree dot fills in, the category progress bars update, and it becomes searchable.

Category ids are `mammals`, `birds`, `reptiles`, `amphibians`, `fish`, `arthropods`, `invertebrates`, `plants`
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
| `index.html`, `species/`, `qa/`, `astronomy/`, `sky/` (old address), `about/`, `search/`, `404.html` | Generated pages (do not edit by hand) |
| `data/taxonomy.json` | The species list: categories, sub-groups, species |
| `data/site.json`, `data/qa.json` | Site text, answered questions |
| `data/tree/` | The evolutionary tree for each category |
| `data/south-africa/` | The other South African animals, added to those trees |
| `data/names/` | Common names for species that the national lists give only in Latin, and wording for groups |
| `data/subspecies/` | Subspecies shown under their species on the trees |
| `content/` | Article fragments |
| `tools/build_site.py` | Builds every page and the search data |
| `tools/inbox.py` | Lists waiting questions, queries and research requests |
| `CLAUDE.md` | Instructions Claude follows here |
| `assets/` | Styles, scripts, images |

## Notes on the species list

The list was transcribed from the uploaded field-guide pages. Bird number 344 is missing in the
source, so 346 birds appear. Groupings inside a category (for example the bird and arthropod
groups) are reading aids chosen for this site; the list itself had none. Scientific names and
spellings are kept as listed and are checked when each article is researched.

## Sources and licences of the South African species

- SANBI, National Biodiversity Assessment 2025 species list (github.com/SANBI-NBA/nba-website), CC BY-NC-SA 4.0
- FishBase and SeaLifeBase, 2021 releases, through the rOpenSci `rfishbase` archive, CC BY-NC
- AviList v2025 (bird genera and families) and the Mammal Diversity Database (mammal names and groups)

These terms allow non-commercial use with credit. Ask SANBI, FishBase and SeaLifeBase before using that part of the site commercially.
