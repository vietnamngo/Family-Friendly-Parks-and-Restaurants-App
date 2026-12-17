# Family-Friendly-Parks-and-Restaurants-App

An app that helps parents find and save parks and kid-friendly restaurants,
with photos, filters such as restrooms, shade and high chairs, and directions.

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
