# Contributing to the MyRaces.Live docs

Thanks for helping! These docs are written by racers, for racers. If something tripped you up at the track, it probably trips up others too.

## Ways to contribute

| You want to… | Do this |
|---|---|
| Report a mistake or something out of date | [Open an issue](https://github.com/cldelcourt/myraces-live-docs/issues/new/choose) |
| Fix a typo or a sentence | Click **Edit on GitHub** at the top of the page on [docs.myraces.live](https://docs.myraces.live), edit, and open a pull request. GitHub forks the repo for you. |
| Add screenshots, a new section, or a new page | Fork the repo, make the change on a branch, preview it locally, and open a pull request |

Keep each pull request to one topic. Small PRs get reviewed faster.

## Before you start

- **Describe what the app does today.** If you're not sure whether a screen or a behavior is current, say so in your PR.
- **English only for now.** Translations aren't open for contributions yet.
- **Don't edit `tos.rst` (Terms of Service).** Open an issue instead; the MyRaces.Live team maintains it.

## Previewing locally

See [Preview the docs locally](README.md#preview-the-docs-locally) in the README. Before opening your PR, make sure this builds **without warnings**:

```bash
sphinx-build -W -b html source build/html
```

The same check runs automatically on every pull request.

## Writing guide

### Style

- Talk to the reader ("you"), keep sentences short, and use numbered steps for procedures.
- Put UI labels in bold, exactly as they appear in the app: **Stream Destinations > YouTube Channels**.
- Use `Note`, `Tip`, `Warning` and `Important` boxes sparingly:

  ```rst
  .. note::
     There is no minimum subscriber requirement to stream to YouTube.
  ```

### Headings

Use the same heading markers as the existing pages:

```rst
===========================
Page title (over and under)
===========================

Section
-------

Subsection
~~~~~~~~~~

Sub-subsection
""""""""""""""
```

### Links between pages

Put a label above a section, then link to it from anywhere:

```rst
.. _default-channel:

Make sure your channel is set as your default channel
-----------------------------------------------------

See :ref:`how to set your default channel <default-channel>`.
```

### Adding a new page

1. Create `source/<page_name>.rst` (lowercase, underscores).
2. Add `<page_name>` to the right `toctree` section in `source/index.rst`, otherwise it won't appear in the menu.

## Screenshots and images

- Put images in `source/_static/images/<topic>/`, named in lowercase with underscores (`stream_status_live.png`).
- Insert them with:

  ```rst
  .. figure:: _static/images/getting_started/stream_status_live.png
          :align: center
          :width: 100%
  ```

- Crop to the part that matters, and keep files under about **500 KB** (roughly 1200 px wide is plenty).
- Delete images your change no longer uses.

### ⚠️ Hide private information

Screenshots are public forever once merged, even if they're removed later. Before you add one, **black out**:

- camera UIDs / device IDs and serial numbers
- account IDs, usernames, emails, phone numbers
- stream keys, passwords, and private or unlisted links
- other people's names or faces, unless they agreed

Use a solid box, not a blur. Blurred text can sometimes be recovered.

## Pull request review

A maintainer reviews every pull request. We may suggest changes. Once it's approved, it gets squash-merged into `master`, and the change appears on [docs.myraces.live](https://docs.myraces.live) after the next site rebuild.

## License

By contributing, you agree that your contributions are licensed under [CC BY 4.0](LICENSE), the same license as the rest of the documentation.
