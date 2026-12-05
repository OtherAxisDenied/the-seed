# Project index

A one-page map of the December 4, 2026 download set. Use this if files get separated and the project has to be rebuilt from the copies on a phone or computer. No source file was changed when this set was packed.

Chat attachments were limited to 25 MB. Two originals were larger than that, so the copies that actually arrived were split parts. The unsplittable originals may still exist in the packing folder; they are the same content.

---

## The ten files (original packing)

| # | File | Size | What it is |
| --- | --- | --- | --- |
| 00 | `00-MANIFEST.txt` | 851 bytes | Short packing list for the set. |
| 01 | `01-essay-the-seam-where-two-eternities-touch.txt` | 34 KB | Full plain-text essay, including Twelve Facets of Charity, The Overarching Principle, We Are Red Giants, and the emblem key. About 5,700 words. |
| 02 | `02-essay-page-horizons.html` | 46 KB | The same essay as a standalone web page, with its styling built in. Opens in a phone browser. The music player and links to other pages need a network connection. |
| 03 | `03-logo-site-terencemckenna.zip` | 17 MB | Logo site source (24 files): the three live pages plus the logo-fix folder. |
| 04 | `04-the-seed-site.zip` | 6 MB | Full THE SEED site source (102 files). |
| 05 | `05-research-notes-and-articles.zip` | 19 MB | Private research archive (66 files). |
| 06 | `06-images-mandalas-screenshots.zip` | 79 MB | Images, mandalas, mandala inbox, and site screenshots (224 files). Too large for chat; use the four split parts instead. |
| 07 | `07-github-anonymous-copy.zip` | 6 MB | Anonymous GitHub-ready copy (92 files). Not yet pushed. |
| 08 | `08-working-files.zip` | 108 MB | Private working tree (397 files). Too large for chat; use the five split parts instead. |
| 09 | `09-backups-and-ipfs-records.zip` | 22 MB | Integrity snapshots, the November 30 public site backup, the public archive, and the IPFS CID record (202 files). |

---

## Split parts (what was actually sent for 06 and 08)

Each part is an ordinary zip, not one slice of a multi-volume archive. To rebuild the full folder, unzip every part into the same empty directory. You do not need a "join" command.

### Images and mandalas — 4 parts

- `split/06-images-mandalas-screenshots-part1of4.zip` — about 23 MB, 32 files. Most of the `images/` folder.
- `split/06-images-mandalas-screenshots-part2of4.zip` — about 23 MB, 118 files. The rest of `images/`, plus `mandalas/`, `mandalas-inbox/`, and the first site screenshots.
- `split/06-images-mandalas-screenshots-part3of4.zip` — about 23 MB, 49 files. More site screenshots.
- `split/06-images-mandalas-screenshots-part4of4.zip` — about 11 MB, 25 files. The last site screenshots.

Together these are the 224 files in 06. Logo before-and-after stills also live in 03, under `work/logo-fix/`.

### Working files — 5 parts

- `split/08-working-files-part1of5.zip` — about 23 MB, 105 files, all under `hosting/` (including earlier page backups and a November 29 site backup).
- `split/08-working-files-part2of5.zip` — about 23 MB, 185 files. The rest of `hosting/` and the start of `work/`.
- `split/08-working-files-part3of5.zip` — about 22 MB, 38 files, `work/`.
- `split/08-working-files-part4of5.zip` — about 22 MB, 14 files, `work/`.
- `split/08-working-files-part5of5.zip` — about 18 MB, 55 files, `work/`.

Together these are the 397 files in 08. Treat this whole set as private. It holds drafts, build scripts, earlier page versions, and other working documents. It is not a public release. See the working-files decision framework in this folder.

---

## What was left out on purpose

Three November 30 full-archive zips (about 40 MB, 83 MB, and 91 MB) were not sent. Their useful content is already in the newer files above. Do not add those three archives to a phone backup, and do not post them.


---

## Where each site actually lives (roots)

Use these folders as the site root when you preview or redeploy. Links are written as if that folder is the top of the site.

**Logo site (Terence McKenna pages).** Unzip 03. The live site root is:

`hosting/terence-mckenna-site/`

It contains `index.html` (the animated emblem), `horizons.html` (the essay page), `bruno.html`, and a host CNAME file. The folder `work/logo-fix/` in the same zip is not part of the live root; it holds before-and-after images and the patch scripts from the December 4 emblem correction.

**THE SEED site.** Unzip 04. The live site root is:

`hosting/site/`

That is the full site source: `index.html`, articles, research pages, mandalas, images, and the other top-level pages. Standing rule: do not add a personal name or a public handle to THE SEED files.

**Anonymous GitHub-ready copy.** Unzip 07. Everything sits under `github-publish/`:

- `the-seed-site/` — THE SEED, ready to be a static site root
- `terence-mckenna-site/` — the logo site, ready to be a static site root
- `tools/emblem/` — scripts to rebuild the emblem geometry
- `README.md` — how to view locally and how to regenerate the emblem

Some pages from the original sites were left out of this copy for privacy. A privacy check on this zip found no personal name, handle, or private-site link.

**Research notes (private).** Unzip 05. You get the main seed archive and its deep addendum, the quote audit, an audio walkthrough, article pages (including "Understanding" and "Hidden Light"), research pages, and logo export previews. This is a private copy, not the cleaned public site.

**Backups and IPFS.** Unzip 09. Start with `ipfs-archive.txt` and `README-BACKUPS.txt`. The November 30 public site zip and the `the-seed-public-archive/` and `integrity/` folders are the preserved public snapshots. URL lists in this zip are a private preservation record; do not paste them into a public page.

---

## Rebuild from scratch

1. Start with this index and `00-MANIFEST.txt` so you know which zip is which.
2. To read the essay with no server, open 01 (text) or 02 (HTML).
3. To rebuild the logo site, unzip 03 and treat `hosting/terence-mckenna-site/` as the site root. Or unzip 07 and use `github-publish/terence-mckenna-site/`.
4. To rebuild THE SEED site, unzip 04 and treat `hosting/site/` as the site root. Or unzip 07 and use `github-publish/the-seed-site/`. 07 is the better starting point if the goal is a public or GitHub copy, because privacy cuts were already made.
5. To preview either site on a computer, open a terminal in that site-root folder and run:

```
python3 -m http.server 8000
```

Then open http://localhost:8000. Each site is plain HTML. There is no build step. Preview from the site root, not from a parent folder, because some links are root-relative.

6. To redeploy a static site, upload that same site-root folder to any static host. Do not upload private working folders or the 05 / 08 / 09 private records. Do not add a personal name to THE SEED files. If you regenerate the emblem, the GitHub copy's README describes `python3 tools/emblem/apply_emblem.py`.
7. Put images back from the four 06 parts (or from 06 itself if you have the 79 MB zip). Logo-fix stills are already in 03.
8. Keep 05, 08, and the private parts of 09 off any public host. Restore them only to a private folder.
9. For the permanent public copy on IPFS, use the current CID in the pinning guide. Do not treat the earlier CID as the public archive.

If a zip will not open on a phone, copy it to a computer and unzip there, then copy out the pages you need. The essay HTML (02) and the text (01) are already small enough to keep on the phone as a readable backup of the essay itself.
