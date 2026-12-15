# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Responsible Software Development with Claude Code'
copyright = '2026, Texas Advanced Computing Center'
author = 'Texas Advanced Computing Center'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx_rtd_theme',
    'sphinx_design',
    'sphinx_togglebutton',
    'sphinx_copybutton'
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# TACC logo
html_logo = 'images/TACC-White-No-Mask.png'


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'

def setup(app):
    app.add_css_file('theme_overrides.css')
    app.add_css_file('css/textstyles.css')
    app.add_css_file('css/toggle.css')

html_static_path = ['_static', 'images/opor4-03_0.png']

# Strip leading "> " (Claude Code), "$ " (shell), and ">>> " (Python) prompts
copybutton_prompt_text = r"> |\$ |>>> |\.\.\. "
copybutton_prompt_is_regexp = True
