# Curtin Bentley campus buildings: data and coverage notes

Last updated 1 Dec 2026. Files: `buildings.json` (for the site) and `buildings.csv` (same data, flat).

## What is in it
- 99 entries: 71 indexed main-campus buildings (4 in the Exchange precinct), 7 student residences, 6 unnamed map labels (117, 125A, 127, 153, 154, 155), B316 (under construction, due 2027) and 14 Curtin buildings in Technology Park (in scope, confirmed 1 Dec 2026).
- Numbers, names, uses and grid references: Curtin Perth Campus Map v26 (19 Jan 2026), a primary source.
- Year known for 25 buildings, architect for 17.
- Every source is tagged primary (Curtin, Curtin Archives, Curtin Properties, inHerit) or secondary (architects, builders, AIA, ArchitectureAU, Business News, Wikipedia).

## Sources searched
- Curtin University Archives: all posts and pages on the archives site and the 50 Years site.
- Curtin Properties: every project page and all 158 news posts and pages.
- Curtin news releases (site search by building name and number).
- Curtin's History and timeline page (accessed 4 Dec 2026). Notes, citation and conflicts are in `sources/curtin-history-timeline.md`.
- inHerit: only four places cover the campus area: 14873 Curtin University (whole campus), 27333 Perth Hockey Stadium, 03523 McKay Street Primary School (fmr) and 02021 Technology Park. No building is on the State Register, and there are no other individual building records.

## Key findings
- Vin Davies (PWD) designed WAIT's first buildings in brick and off-form concrete (Curtin history and Archives). The only building a Curtin source directly credits to him is the TL Robertson Library (105, opened 1972). The B303 "Vin Davies Building" is named after him.
- B402 (Business and Administration, 1975) is probably by Cameron, Chisolm and Nicol, from inHerit's "School of Business and Administration" entry.
- B610 is the Brodie Hall Building (ex CRA, 1985, Forbes and Fitzhardinge), the most decorated building in the dataset.
- The Geodesic Dome (part of B111, 1977, Harler Dunne Group) reopened as a pavilion in April 2026.

## Remaining gaps
- No source maps Vin Davies or PWD to most 1960s building numbers. inHerit names an "Architecture Building", "Physics Buildings" and "Social Science Building" without numbers. Wikipedia (secondary) dates the Architecture and Planning building to 1969.
- The Archives hold a large architectural plans collection, but it is not online. Asking the Archives directly would be the way to confirm original architects and dates for each building.
- No architect found for Curtin Stadium, the Engineering Pavilion (215) or the Chemistry Precinct (500).
- Technology Park: no year or architect found for 601-609, 611, 612, 614, 616, 619 or 620. No public source pairs most of these numbers with street addresses.
- Source conflicts are recorded in each entry's notes, for example the Stadium date and the ARRC opening year.

## Building footprints (footprints-osm.geojson)
- 333 building polygons (WGS84) from OpenStreetMap, fetched 2026-12-01 via the OSM API, kept only if they sit inside the OSM Curtin campus, residence or Technology Park areas. Rebuild with scripts/osm_footprints.py. See `scripts/README.md` for how to run all the build scripts.
- Licence: ODbL 1.0. Any site using it must show "© OpenStreetMap contributors" with a link to https://www.openstreetmap.org/copyright, and a modified database must be shared under ODbL.
- Each feature has `curtin_number` (read from OSM name/ref/address tags), `list_number` (the matching buildings.json entry, `exact` or `parent` for sub-blocks like 119A), and its OSM id.
- Matches 96 of the 99 listed buildings. 83 match through OSM tags. The other 13 were matched by georeferencing the Curtin Perth Campus Map v26.1 PDF (primary source) against the already-matched buildings (affine fit, median error 7 m) and taking the OSM footprint under each map label. These carry `list_match: campus-map-v26` and a `match_confidence`:
  - High: 217, 601, 603, 605, 610, 611, 614, 616, 619, 620.
  - Medium: 602 (rotated label; OSM shape only roughly matches the map's H plan), 125A (very small shed).
  - Low: 604 (the map shows Building 604 Unit 6 as a small unit; OSM only has the larger building around it).
- Still unmatched: 609 and 612 are not drawn in OSM, and 316 is still mapped as a construction site.
- MazeMap (campus 296) has better outlines for all of these, but its terms prohibit extracting data without a written agreement; Curtin owns that data.

## Artworks and gardens (artworks.json / artworks.csv)
Added 1 Dec 2026. 29 entries: the 25 stops on Curtin's 2026 audio tour map, plus 3 murals that were on the 2021 map but are gone from the 2026 one (`status: removed_from_tour`; whether they still exist is unconfirmed).
- Each entry has title, artist, year, medium, nearest building number (matches buildings.json), approximate lat/lon, description, SoundCloud audio link, image links and tagged sources.
- Coordinates: tour-map markers georeferenced against OSM footprints (affine fit, median error about 15 m). `osm_nearest_building` is a computed cross-check. Scripts: `scripts/tourmap_georef.py`, `scripts/artworks_data.py`, `scripts/artworks_build.py`.
- The goo.gl links printed on both maps are dead (goo.gl shut down). Audio links point to Curtin's SoundCloud playlist instead.
- 16 murals and (H)EARTH come from FORM's PUBLIC Campus 2016 festival (4-10 Apr 2016). Primary sources: Curtin Properties' Public Campus 2016 page (photos), FORM's 2016 location map, Curtin News 6 Apr 2016.
- Howard Taylor works: dates and provenance from John Curtin Gallery event pages (primary).
- Images are linked, not copied. None are openly licensed as far as stated.

### Gaps
- No online primary source gives year or medium for Three Figures (Kalamaras), Mardarburdar Alignment II (David Jones) or Loco Form (Lou Lambert). Their descriptions lean on one blog (secondary). The audio narrations probably contain this; they were not transcribed.
- The John Curtin Gallery has no public online catalogue of the Curtin University Art Collection. Asking the Gallery (Collection Coordinator) would fill the gaps above.
- Curtin's other public art (e.g. Robert Juniper's Seedlings, Anne Neil's Murmur, Janet Laurence's CLIFF, Walter Jack's Other Views, the Exchange works, Tree Forms, Transitions) is not on the tour and not yet in the dataset.

## Building page content (building-pages.json / building-pages.md)
Added 3 Dec 2026. Draft content for each building page: Architect, The building, Style and influences, key facts, and photos. Built by `scripts/pages_build.py` from `scripts/pages_data.py` (edit the data file, then rerun).
- Every text block lists its sources with a primary flag. Architect and builder project pages, AIA award pages, ArchitectureAU, the Taylor biography of Vin Davies and Mosqpedia are tagged secondary. Notes mark inferences, such as Brutalist style attributed from date and materials.
- Coverage: 30 buildings have an architect, 26 have all three sections, 72 have photos. Shared texts: a Vin Davies biography and a WAIT-era Brutalism paragraph are reused where relevant.
- New primary facts from building plaques (photographed on Commons): opening dates for 004 (1997), 108 (2011), 201 (26 Mar 1971), 204 (Nov 1974), 205 (6 May 1977), 211 (4 Aug 1994), 304 (7 Dec 2016), 311 (26 Jul 1980; Commons caption says June), 312 (15 Jun 1990), 401 (17 Nov 1972), 408 (10 Jun 2005).
- New architects: 108 The Buchan Group (Curtin news), 215 TRCB, 304 Silver Thomas Hanley, 105 stage two Brand Deykin and Hay (Library history), 101/102 Curtin Connect fit-out Geyer Design, 202/203/212 relife Gresley Abas, 302 Hayman upgrade With Architecture Studio, 433 nettletontribe, 613 ARRC possibly Christou Casella and Jee (unverified).
- B305 was the original 1960s Chemistry building (CHIRI refurbishment 2012).

### Photos
- All photos are from Wikimedia Commons, which has per-building categories under Category:Curtin University (about 690 files, nearly all by user Orderinchaos under CC BY-SA 4.0 or CC BY 4.0; a few public domain). Each photo entry has file name, licence, author, date, Commons page and a direct image URL (Special:FilePath).
- Attribution is required for CC BY and CC BY-SA: credit "<author>, <licence>, via Wikimedia Commons" with a link. CC BY-SA also requires derivatives (crops, edits) to be shared under the same licence.
- Licences for 420 and 433 photos are inferred from the category and should be checked. No public domain historical (1960s-70s) photos were found; the Curtin Archives photos are not openly licensed.
- Commons is not reachable from the cloud container; it was read through the built-in browser.

### Gaps
- 27 buildings still have no page text (mostly minor, Technology Park and residence buildings). Original architects for most 1960s-80s buildings remain unconfirmed; the Curtin Archives architectural plans collection is the best lead.
- Not searched: Trove and State Library WA catalogue (not reachable from this environment).

## Artwork page content (artworks-content.json / artworks-content.md)
Added 3 Dec 2026. Draft text for each artwork page: an "About the work" section and an "About the artist" section with a dated career history to date, for 30 artworks and 21 artists. Every fact carries a source flagged primary (Curtin, John Curtin Gallery, FORM, or the artist's own site or words) or secondary. Edit `scripts/artworks_content_data.py`, then run `scripts/artworks_content_build.py`.
- Openly licensed photos (Wikimedia Commons and Flickr, mostly CC BY / BY-SA; Flickr ones are non-commercial) were found for 11 works, each with licence, author, date and match confidence (confirmed / probable / possible). None found for the other 19.
- Copyright: Australian freedom of panorama (Copyright Act s65) covers sculptures only. Photos of murals still need the muralist's permission.
- Gaps: no primary bio for Karim Jabbari, Tellas, Rustam QBic, Liam Dee or Jessee Lee Johns; no source names Three Figures, Loco Form or Mardarburdar Alignment II, and the David Jones identity is unconfirmed; no garden designers found; Curtin sources give three locations for the Spiritual Garden.

## Long-form artwork pages (artwork-pages/)
Added 3 Dec 2026. One Markdown page per artwork (30 pages, about 14,800 words of prose), written in an academic art-writing voice, with "The work" and "The artist" sections (gardens: "The garden" and "Designers and custodians"). Facts are footnoted; each note says primary or secondary. Interpretive readings are the author's and are worded as such. `artwork-pages/README.md` is the index. Edit the prose above the marker line in each page; `scripts/artwork_pages_build.py` regenerates the photographs, audio link and notes below it.

## Expanded building pages (pages/)

`pages/` holds one Markdown file per building (99 files) with longer, academic-register text: a lead paragraph, an "at a glance" table, sections on the architect, the building and its architectural and historical context, Commons photographs with credits, and a numbered source list split into primary, secondary and further reading. `pages/README.md` indexes them.

- Generated by `scripts/pages_write.py` from `scripts/prose_a.py` (003-217), `prose_b.py` (300-433), `prose_c.py` (500-620) and the shared context essays in `scripts/prose_context.py` (WAIT Brutalism, late twentieth century, contemporary, Exchange, residences, Technology Park, services, sport). Edit those and rerun.
- Citation tokens `{source-id}` become numbered references; `{bg}` renders as [bg] and marks background knowledge or inference that should be checked before publication.
- The writer fails the build on em-dashes, unresolved tokens and the banned "is not X. It is Y" / "Not because" phrasings.
