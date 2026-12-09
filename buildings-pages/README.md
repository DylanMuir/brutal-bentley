# Building pages

One folder per building, named `<number>-<slug>` (the slug is the page's web address). Each holds `description.md` (lead paragraph, then `## Architect`, `## Building` and `## Context`, each optional) and, where there is one, `on-site.md` (the walking notes). `shared/` holds passages used by several buildings, pulled in with `{{include: <name>}}`.

Tabular facts (name, dates, architect, use, which context essays to show) are in `buildings.csv`; sources cited as `[^source-id]` are in `sources.csv` (`[^bg]` marks background knowledge and is not shown); essays are in `essays/`. See "Content sources" in the top-level README.
