# Article fragments

Put a finished article here as `content/<category>/<species-slug>.html`, for example
`content/mammals/hippopotamus.html`. Run `python3 tools/build_site.py` and the
"article in preparation" page for that species becomes the published article.

The file is an HTML fragment (no `<html>` or `<body>`). An optional first line sets the
summary, date and reading time used on the page and in search:

    <!-- meta: {"summary": "One or two sentences.", "updated": "2027-01-15", "read": 12, "sci": "Hippopotamus amphibius"} -->

Use `{{ROOT}}` at the start of image and link paths so they work from any folder, e.g.
`<img src="{{ROOT}}assets/img/hippo-call.svg" alt="...">`.

Structure: a "How it got its name" box (`<div class="name-box"><h3>How it got its name</h3>`), then `<h2 id="short-id">`
sections, figures as `<figure><img ...><figcaption>...</figcaption></figure>`, evidence notes as `<div class="evidence">`,
references at the end of each paragraph as `<sup class="ref">[1]</sup>`, and a final `<h2 id="references">` with a numbered
`<ol class="refs">` list. `hippopotamus.html` is the model.

Every `<h2>` section gets a **?** and a **Query** button by itself. Keep each `id` unchanged once the article is published:
answers to questions are attached to it (see `CLAUDE.md`).
