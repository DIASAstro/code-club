# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "Code Club"
author = "H. le Roux and D.M. Hollman"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx_design",
    "sphinx_gallery.gen_gallery",
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "pydata_sphinx_theme"
html_static_path = ["_static"]
html_theme_options = {
    "logo": {
        "image_light": "images/logo.png",
        "image_dark": "images/logo.png",
    },
    "github_url": "https://github.com/ResearchAxolotl/software-in-research",
}
html_sidebars = {
    # Add pages here to remove their left sidebar.
    "get-started": [],
    "open-topics": [],
}

sphinx_gallery_conf = {
    "examples_dirs": "../content/",  # path to your example scripts
    "gallery_dirs": "content",  # path to where to save gallery generated output
    "filename_pattern": r"\.py",  # run all .py files
    "download_all_examples": False,
}

html_css_files = []
html_css_files.append("hide-download-prompt.css")
