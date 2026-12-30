# Changelog

Every change pushed to this repository, newest first. This file is updated automatically.

### 2026-12-30 15:50 PST · `main` · vietnamngo

**Merge pull request #5 from vietnamngo/claude/more-anacortes-spots** ([`e6f46f4`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/e6f46f45341f24c9043aef5fdb5a66a752be1849))

Add nine more Anacortes places

### 2026-12-30 15:44 PST · `claude/more-anacortes-spots` · claude

**Add nine more Anacortes places** ([`b3bcc77`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/b3bcc77798c5ffaf4bbdd9a3d48b9c7ec83734f2))

New starter places: Shugarts Playground, Seafarers' Memorial Park,
Kiwanis Waterfront Park, Bowman Bay, Rosario Beach, Cranberry Lake swim
beach, Dad's Diner, Calico Cupboard and Anthony's at Cap Sante Marina.
Browsers with a saved list get each new starter once; edits and
deletions are kept.

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01M4cU4wJG6beDxvV3tHHET3

Changed: `README.md`, `index.html`

### 2026-12-22 09:26 PST · `main` · vietnamngo

**Merge pull request #4 from vietnamngo/claude/visited-counter** ([`45d2f79`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/45d2f79246bf41b52da2570d0b83c1b768bc5625))

Add a visited counter to each place

### 2026-12-22 09:24 PST · `claude/visited-counter` · claude

**Add a visited counter to each place** ([`3411a2d`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/3411a2dc8951ba400a74af61e4f4ac6f6cf88671))

Each place's page has a "We went today" button (tap again to undo),
a date picker to add past visits, and a list of every visit with a
button to remove one. Cards and the map card show "Visited 3 times ·
last Dec 20" or "Not visited yet", and a new "Not visited lately" sort
puts the places you haven't been to in longest first. Visits are kept
as local dates on the place, so the family list shares them, and
editing a place keeps them.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01M4cU4s7zr6rFcipcsTkuCS

Changed: `README.md`, `index.html`

### 2026-12-22 08:50 PST · `main` · vietnamngo

**Merge pull request #3 from vietnamngo/claude/map-view** ([`ca24937`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/ca249376f862eca87598b74a66c12697815922df))

Add a map view of Anacortes and Deception Pass

### 2026-12-22 08:32 PST · `claude/map-view` · claude

**Add a map view of Anacortes and Deception Pass** ([`da5ed4b`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/da5ed4bf379dcfd2a5bd72ea7bfeaa79be2ccd39))

A List/Map switch shows every place as a pin on a map drawn from
OpenStreetMap data (via Overture Maps): coastline, parks and forest,
lakes, roads and labels for bays and lakes. Drag and pinch or use the
buttons to zoom; tap a pin for its card with Open and Directions.
Adding or editing a place has a small map to drop its pin, a place's
page has "Show on map", and places without a pin are listed under the
map. The seven Anacortes starter places now have map coordinates.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01M4cU4s7zr6rFcipcsTkuCS

Changed: `README.md`, `index.html`

### 2026-12-18 08:39 PST · `main` · vietnamngo

**Merge pull request #2 from vietnamngo/claude/anacortes-starter-places** ([`8652709`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/8652709ffaa144766c5027d51bf28a2ec006af0f))

Start the app with seven Anacortes places; change log in Pacific time

### 2026-12-18 08:35 PST · `claude/anacortes-starter-places` · claude

**Show change log times in Pacific time and log the first commit** ([`af2804f`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/af2804fe7c8aec16ff9d9a66a7658fa2035dad55))

Every entry now shows its time in Pacific time (PST or PDT), including
older entries that were in UTC. The Initial commit, made before the
automatic log existed, is added by hand at the bottom.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01M4cU4s7zr6rFcipcsTkuCS

Changed: `CHANGELOG.md`, `scripts/update_docs.py`

### 2026-12-18 08:30 PST · `claude/anacortes-starter-places` · claude

**Start the app with seven Anacortes places** ([`bd4875d`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/bd4875d072719dcf5e8eba43eeebf8e88d29fbce))

On a browser's first visit, the app now shows Washington Park, John
Storvik Playground, Sunset Beach, West Beach, Rockfish Grill, Lucky
Chopsticks and De Asian, with addresses, features and notes checked
against public listings. Edits and deletions are kept in that browser
as before. The README mentions them.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01M4cU4s7zr6rFcipcsTkuCS

Changed: `README.md`, `index.html`

### 2026-12-17 09:39 PST · `main` · vietnamngo

**Merge pull request #1 from vietnamngo/claude/changelog-automation** ([`59d7fc2`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/59d7fc26686ce8e0f6214d3b1edc3bf38d92a459))

Add the Little Outings app, automatic changelog and README tools list

### 2026-12-17 09:37 PST · `claude/changelog-automation` · claude

**Add the Little Outings app** ([`03c4020`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/03c402035a4931e8c69b16150cb2d8428ba71a2e))

index.html is the whole app: families save parks, beaches and
kid-friendly restaurants with photos, filter by what's there (restrooms,
shade, lifeguards, high chairs and more), keep favorites and get
directions. The README now describes it and how to open it.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01M4cU4s7zr6rFcipcsTkuCS

Added: `index.html`

Changed: `README.md`

### 2026-12-17 09:30 PST · `claude/changelog-automation` · claude

**Credit the app idea to its author and acknowledge AI use** ([`483c545`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/483c5450ea8f10c7b7e3ba3745b596a86fc8ac34))

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01M4cU4s7zr6rFcipcsTkuCS

Changed: `README.md`

### 2026-12-17 09:24 PST · `claude/changelog-automation` · claude

**Remove stray Python cache file and ignore caches** ([`c94fc58`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/c94fc58375cae254702a9017361d2ea8e58b3d0e))

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01M4cU4s7zr6rFcipcsTkuCS

Added: `.gitignore`

Removed: `scripts/__pycache__/update_docs.cpython-313.pyc`

### 2026-12-17 09:23 PST · `claude/changelog-automation` · claude

**List changed files even when GitHub's push data leaves them out** ([`cf9b88a`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/cf9b88a5419959c0ae2a98b6c4c854e5a1c14b2c))

When a push creates a branch, GitHub sends commits without their file
lists. The script now reads them from git in that case.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01M4cU4s7zr6rFcipcsTkuCS

Added: `scripts/__pycache__/update_docs.cpython-313.pyc`

Changed: `scripts/update_docs.py`

### 2026-12-17 09:22 PST · `claude/changelog-automation` · claude

**Add automatic changelog and README tools list** ([`d2e999b`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/d2e999bff1a5fc62c265fedffb215613b7ad5dca))

A GitHub Action runs on every push to any branch. It logs each commit
in CHANGELOG.md (date, branch, author, message, files) and rebuilds the
Tools list in README.md from the tools/ folder, noting tools added or
removed.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01M4cU4s7zr6rFcipcsTkuCS

### 2026-12-17 09:18 PST · `main` · vietnamngo

**Initial commit** ([`33f0e4f`](https://github.com/vietnamngo/Family-Friendly-Parks-and-Restaurants-App/commit/33f0e4f4499eca4c27b5f05faa7fdd6100e5f440))

Added: `README.md`

_Added to the log by hand: this commit came before the automatic log existed._
