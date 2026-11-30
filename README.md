# Internship Report · AWS Cloud Security

This repository contains the actual internship report and a bilingual website based on the layout of the [FCJ workshop sample](https://workshop-sample.awsfcaj.com/). Report content lives in [`content/`](content/); the site uses the MIT-licensed Hugo Learn theme (vendored in [`themes/hugo-theme-learn/`](themes/hugo-theme-learn/)).

The AWS logo in `static/images/aws-logo.svg` comes from the linked sample and remains an AWS trademark; it is separate from the theme's MIT license.

View the website at <https://namp86392-star.github.io/SE196270_workshop_NamPG/>. GitHub Pages publishes the Hugo build from `main`.

The home page uses the student details and portrait supplied by the report author. Sections with no supplied report text show an empty state. They are not filled with sample or invented material.

## Run locally

Install [Hugo 0.134.3](https://github.com/gohugoio/hugo/releases/tag/v0.134.3), then run:

```sh
hugo server
```

Open the local URL printed by Hugo. To generate static files, run `hugo --minify`; output is written to `public/` and is ignored by Git.

## Update the report

- Edit English Markdown in `content/**/index.md` or `_index.md`.
- Edit Vietnamese Markdown in the matching `index.vi.md` or `_index.vi.md`.
- Update student information in both home page files, `content/_index.md` and `content/_index.vi.md`. The portrait is `static/images/student-profile.png`.
- If adding a new page without front matter, run `python scripts/prepare_content.py` to add navigation metadata.

The site source is stored on GitHub. This repository does not deploy to AWS.

## Group project submission

The bilingual Proposal describes the LumaLearn AWS Lightsail design. The two files for the group submission are [`static/submission/LumaLearn-group-summary.md`](static/submission/LumaLearn-group-summary.md) (Problem Statement, Proposed Solution, End-to-end Workflow, Additional, Cost in English and Vietnamese) and [`static/submission/LumaLearn-architecture.xml`](static/submission/LumaLearn-architecture.xml) (editable draw.io architecture with embedded icons). The Proposal pages also show a PNG preview of that same diagram. Submit the Markdown and XML files through the course submission link; publishing them in this repository does not submit the assignment automatically.
