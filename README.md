# MyRaces.Live Documentation

User documentation for [MyRaces.Live](https://myraces.live), the live streaming platform for racers: getting started, multistreaming, overlays, the MineA5 camera, and more.

**📖 Read the docs at [docs.myraces.live](https://docs.myraces.live).**

The docs are written in [reStructuredText](https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html) and built with [Sphinx](https://www.sphinx-doc.org/).

## Contributing

Spotted a mistake, or know a trick other racers should know about? Contributions are welcome.

- **Quick fix:** click **Edit on GitHub** at the top of any docs page, make your change, and open a pull request.
- **Bigger change:** fork this repo, preview your change locally (see below), and open a pull request.
- **Not sure how to fix it?** [Open an issue](https://github.com/cldelcourt/myraces-live-docs/issues/new/choose).

See [CONTRIBUTING.md](CONTRIBUTING.md) for the details.

## Preview the docs locally

You need Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
make html                        # Windows: make.bat html
```

Then open `build/html/index.html` in your browser. Run `make clean` first if pages look out of date.

## Repository layout

```text
source/
├── index.rst          # Home page and left-hand menu
├── *.rst              # One file per page
├── conf.py            # Sphinx configuration
└── _static/
    ├── images/<topic>/ # Screenshots and pictures, one folder per topic
    ├── css/custom.css
    └── js/custom.js
```

## License

The documentation is © Earlybird Racing LLC (MyRaces.Live) and licensed under [Creative Commons Attribution 4.0 (CC BY 4.0)](LICENSE). By contributing, you agree that your contributions are licensed under the same terms.
