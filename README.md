# Family-Friendly-Parks-and-Restaurants-App

An app that helps parents find and save parks and kid-friendly restaurants,
with photos, filters such as restrooms, shade and high chairs, and directions.

## The app: Little Outings

[`index.html`](index.html) is the whole app: one page that runs in any browser,
on phones and computers. Families use it to save the parks, beaches and
kid-friendly restaurants they like, and to find the right one quickly.

- **Save places** with a name, address, star rating, best ages, price (restaurants), notes and photos.
- **Tick what's there**, such as a playground, restrooms, shade, a fence, a splash pad, a lifeguard,
  calm water, showers, a kids menu, high chairs or a changing table.
- **Filter and search**: Parks, Beaches, Restaurants and Favorites tabs, "must have" buttons,
  search, and sorting by rating, newest, name or least recently visited.
- **Map view**: switch from List to Map to see every place as a pin on a drawn map of Anacortes
  and Deception Pass. Drag and zoom, tap a pin for its card, and drop a pin when adding or editing a place.
- **Visited counter**: a "We went today" button on each place, past visits added by date, a list of
  every visit, and "Visited 3 times · last Dec 20" on each card. Sort by "Not visited lately" to find
  places you haven't been to in a while.
- **Favorites and directions**: a heart for favorites and a Directions button that opens Google Maps.
- **Find new places**: one-tap Google Maps searches for playgrounds, splash pads, family beaches,
  kid-friendly restaurants and more near you.
- Light and dark mode, and large buttons that are easy to tap.

### Opening it

Download `index.html` and open it in a browser, or turn on GitHub Pages for this repository
(Settings → Pages → deploy from the `main` branch) to get a link anyone can open.

On a first visit it starts with 16 places around Anacortes, WA:

- **Parks:** Washington Park, John Storvik Playground, Shugarts Playground, Seafarers' Memorial Park
  and Kiwanis Waterfront Park
- **Beaches:** Sunset Beach, West Beach, Bowman Bay, Rosario Beach and Cranberry Lake
- **Restaurants:** Rockfish Grill, Lucky Chopsticks, De Asian, Dad's Diner, Calico Cupboard and
  Anthony's at Cap Sante Marina

If you already have a saved list, places added to this set later show up in it once, and your own
edits and deletions are kept. Addresses and features were checked against public listings in December 2026;
each place's notes say what to confirm before going. Edit or delete them like any other place.

Opened this way, places and photos are saved in that browser only. The shared family list,
where everyone sees the same places, works on the version hosted as a Claude page.

### Map data

The map is drawn from [OpenStreetMap](https://www.openstreetmap.org/copyright) data, taken from
[Overture Maps](https://overturemaps.org/) (release 2026-12-16), and covers Anacortes, Fidalgo Island
and Deception Pass. Map data © OpenStreetMap contributors, available under the Open Database License.
It is built into `index.html`, so the map works with no connection to a map service.

## Idea and AI use

The idea for this app, and the choice of what it should do, are mine
([vietnamngo](https://github.com/vietnamngo)). I built it with the help of AI:
Claude, by Anthropic, helped write the code and documentation, including the
automatic change log and Tools list. Changes made with Claude are marked in
their commit messages.

## Tools

<!-- TOOLS:START -->
_No tools yet. Add a file or folder to `tools/` and it will be listed here._
<!-- TOOLS:END -->

## Change log

Every change pushed to any branch is recorded in [CHANGELOG.md](CHANGELOG.md),
newest first, with the date, branch, author, message and files touched.

## How the automatic updates work

A GitHub Action ([.github/workflows/changelog.yml](.github/workflows/changelog.yml))
runs on every push and calls [scripts/update_docs.py](scripts/update_docs.py), which:

1. adds an entry to `CHANGELOG.md` for each commit in the push, noting any tool added or removed;
2. rebuilds the Tools list above from the `tools/` folder;
3. commits those two files back to the same branch.

To keep a commit out of the log, put `[skip changelog]` in its message.
