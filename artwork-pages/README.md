# Artwork pages

One Markdown file per artwork or garden, named by its id in `artworks.csv` (which also holds the title, artist, year, location and audio link). The file holds the prose only: a lead line, then sections such as `## The work` and `## The artist` (gardens: `## The garden`, `## Designers and custodians`). Sources are cited as Markdown footnote references, `[^source-id]`, with the details in `sources.csv`; the build numbers them and adds the Sources list. `[^bg]` marks background knowledge and is not shown. See "Content sources" in the top-level README.
