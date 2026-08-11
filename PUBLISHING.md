# Publishing to GitHub

This repository is ready to publish.

## With the GitHub website

1. Create a new public repository named `creating-editorial-travel-diary-posters`.
2. Do not add a generated README, license, or `.gitignore` during repository creation.
3. Upload the contents of this folder to the repository root.
4. Keep `SKILL.md` at the repository root.
5. Create a release/tag named `v1.0.0` after the first commit if you want a stable installable version.

## With GitHub CLI

```bash
git init
git add .
git commit -m "Initial release: creating-editorial-travel-diary-posters v1.0.0"
git branch -M main
gh repo create creating-editorial-travel-diary-posters --public --source=. --remote=origin --push
```

## Suggested repository description

> Agent Skill for travel-themed editorial collage posters, magazine-style diary layouts, structured scrapbook travel compositions, and source-faithful photo posters.

## Suggested topics

`agent-skills`, `codex`, `skill`, `image-generation`, `image-editing`, `travel-collage`, `editorial-design`, `scrapbook`, `magazine-poster`
