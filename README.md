# The In-House Tax Desk

Tax technical notes from inside a tax department. One note a week.

## How the site works

- Each note is one Markdown file in `notes/`.
- On every change, GitHub runs `build.py`, which turns the notes into `notes.json` and publishes the site with GitHub Pages.
- The newest note automatically becomes "Note of the week".
- The site also rebuilds every Monday at 06:00 UTC, so a note dated in the future goes live on its date.

## Adding a note

1. Open the `notes/` folder on GitHub and click **Add file → Create new file**.
2. Name it `YYYY-MM-DD-short-title.md`, for example `2026-12-07-pillar-two-elections.md`. The part after the date becomes the note's web address.
3. Paste this at the top and fill it in:

   ```markdown
   ---
   title: Your title
   date: 2026-12-07
   topic: pillar-two
   deck: One or two sentences that sum up the note.
   ---

   Your first paragraph.

   ### A subheading

   - A bullet point
   - Another bullet point
   ```

4. Click **Commit changes**. The site updates in a minute or two. Progress shows under the **Actions** tab.

## Topics

The topic ids are listed in `topics.json`:

| id | Shown as |
|---|---|
| `pillar-two` | Pillar Two |
| `transfer-pricing` | Transfer pricing |
| `tax-accounting` | Tax accounting |
| `reporting` | CbCR and reporting |
| `controversy` | Audits and controversy |
| `tax-tech` | Tax technology |

To add or rename a topic, edit `topics.json`. If a note uses a topic id that is not in the list, the build stops and the Actions tab shows which file is wrong.

## Markdown basics

- Blank line between paragraphs
- `### Subheading`
- `- bullet`
- `**bold**`, `*italic*`
- `[link text](https://example.com)`

## Previewing on your own computer (optional)

```
pip install markdown
python build.py
python -m http.server -d _site
```

Then open http://localhost:8000.
