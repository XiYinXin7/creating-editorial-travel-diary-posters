# 旅行杂志剪贴海报

**Skill ID:** `creating-editorial-travel-diary-posters`

A reusable Agent Skill for creating travel-themed editorial collage posters, magazine-style diary pages, structured scrapbook posters, and fashion-travel compositions.

It is designed for agents that can inspect images. Final rendering still requires an image-generation, image-editing, or compositing tool.

## What it standardizes

- one dominant hero image
- 2–5 supporting photo modules
- editorial title hierarchy
- paper notes / list blocks
- travel/location/style metadata
- restrained tactile paper details
- warm low-saturation palette
- structured composition instead of random collage
- explicit rule to ignore third-party logos as style-defining features

## Repository structure

```text
creating-editorial-travel-diary-posters/
├── SKILL.md
├── README.md
├── LICENSE
├── PUBLISHING.md
├── references/
│   ├── style-dna.md
│   └── qa-rubric.md
├── examples/
│   └── requests.md
├── tests/
│   └── activation-cases.md
├── scripts/
│   └── validate_skill.py
└── .github/
    └── workflows/
        └── validate-skill.yml
```

## Install

### Project-level

Copy this folder into:

```text
.agents/skills/creating-editorial-travel-diary-posters/
```

### User-level

A common cross-client location is:

```text
~/.agents/skills/creating-editorial-travel-diary-posters/
```

The folder name must match the `name` field in `SKILL.md`.

## Use

Example:

```text
Use creating-editorial-travel-diary-posters.
Turn these travel photos into a 4:5 editorial diary poster.
Keep the person and outfit unchanged.
```

## Important capability note

A Skill is a workflow, not an image model.

If the host agent has an image-generation/editing tool, the skill directs that tool and requires a QA pass before delivery.

If the host does not have an image-rendering tool, the skill should produce a production-ready art-direction prompt instead of pretending it rendered the image.

## Validate

Run:

```bash
python scripts/validate_skill.py
```

The validator checks:
- required YAML frontmatter
- valid skill name
- folder/name match
- description and compatibility lengths
- required referenced files
- recommended `SKILL.md` line limit

## Publish

See [`PUBLISHING.md`](PUBLISHING.md) for a ready-to-run GitHub publishing flow.

## License

MIT.
