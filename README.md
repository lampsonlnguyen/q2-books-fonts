# Q2 Books Fonts

Optional reading and script font packs for [Q2 Books](https://github.com/lampsonlnguyen/q2-books). Font sources and licenses are pinned by the generator. Release assets will contain independently installable ZIPs, SHA-256 checksums and a versioned catalog. No firmware files are included.

The core app retains Noto Sans and its matching smooth-rendering assets. Optional packs preserve the existing 8–14 pt CPFONT layout and matching TrueType sources where available. Existing SD-card fonts remain usable offline. In-app installation is under development; no published packs are claimed yet.

## Development and provenance

The font-generation tools were imported from q2-books (GPL-3.0 source distribution); the generated font assets retain their own upstream font licenses, included in every pack. Upstream source revisions and pinned 12pt asset digests are retained unchanged. The source code license does not replace the separate font licenses.

Changes to font-generation tools or the release workflow on main automatically build, verify and publish the next patch release, starting with `fonts-v1.0.0`. The workflow can also be started manually from Actions. README-only changes do not trigger releases. Failed builds are not published. The pack ZIP contents are relative to `.books/fonts/` and the manifest contains per-file sizes and SHA-256 digests. Existing font files can coexist with new ones. The CJK and Korean packs are separate. Thai is not an independently generated pack in the current upstream script list.

## Shared UI resources (Ambient and Wallpapers)

`ui/translations/<language>.tsv` uses English / English / translation columns. Vietnamese (`vi`) is the initial independently maintained language. Apps can download these small files over HTTPS from main; firmware language packs remain a fallback. A separate UI workflow publishes immutable `ui-<commit>` releases with Q2G2 bitmap glyphs, licenses, translations and SHA-256 catalog, explicitly not latest. The Books font release API and catalog are unchanged. Shared cache: `/mnt/mmc/q2-resources/ui/`. Add other language TSVs using the same format.
