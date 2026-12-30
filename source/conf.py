# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'MyRaces.Live Documentation'
copyright = '2026, MyRaces.Live - EarlybirdRacing LLC'
author = 'MyRaces.Live team'
release = '1.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['sphinx_sitemap', 'sphinxext.opengraph']
sitemap_url_scheme = '{link}'
sitemap_excludes = ['search.html', 'genindex.html', 'live_timing_table.html']
ogp_site_url = 'https://docs.myraces.live/'
ogp_image = '_static/mrl_logo.png'
ogp_social_cards = {'enable': False}

templates_path = ['_templates']
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

#html_theme = 'alabaster'
html_title = 'MyRaces.Live Documentation Hub'
html_baseurl = 'https://docs.myraces.live/'
html_static_path = ['_static']
html_extra_path = ['robots.txt']
html_favicon = "_static/images/logos/doc_favicon.png"


# -- Custom theme configuration : We are using "Read the Docs" ----------------
import sphinx_rtd_theme

# Set the theme name
html_theme = 'sphinx_rtd_theme'

# Add the theme to the path (older versions may require this)
#html_theme_path = [sphinx_rtd_theme.get_html_theme_path()]

html_logo = "_static/images/logos/mrl_logo.png"

html_theme_options = {
    'logo_only': True,
    'titles_only': False, # Set this to False to ensure sub-headers are included in the search index
    'vcs_pageview_mode': 'edit', # "Edit on GitHub" opens the editor, not the file view
}

# Show an "Edit on GitHub" link on every page (opens the GitHub web editor,
# which forks the repo and opens a pull request for outside contributors).
html_context = {
    'display_github': True,
    'github_user': 'cldelcourt',
    'github_repo': 'myraces-live-docs',
    'github_version': 'master',
    'conf_py_path': '/source/',
}

# This is critical: if Sphinx doesn't have the source,
# it can't show paragraphs in the search results
html_copy_source = True

# -- Custom CSS configuration -------------------------------------------------
from docutils import nodes


def copy_meta_description(app, doctree):
    for node in doctree.findall(nodes.meta):
        if node.get('name') == 'description':
            app.env.metadata[app.env.docname]['og:description'] = node['content']


def setup(app):
    app.add_css_file('css/custom.css')
    app.connect('doctree-read', copy_meta_description)


# -- Add custom js files -------------------------------------------------
html_js_files = ['js/custom.js']