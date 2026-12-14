.. _prerequisite-setup:

==================
Prerequisite Setup
==================

Using Claude Code (Desktop) with git, GitHub, and uv

Please complete this checklist **before the first session**. It should take
about 15-20 minutes. If anything fails, run the verification commands in
Step 5.

.. contents:: Steps
   :local:
   :depth: 1


Before You Start
================

* [ ] I know how to open a terminal on my computer:

  * **macOS:** Terminal (Applications > Utilities)
  * **Windows:** PowerShell (Start menu > type "PowerShell")
  * **Linux:** your distribution's terminal application

* [ ] I have a GitHub account (free): https://github.com/signup
* [ ] I have a Claude account with Claude Code access: https://claude.ai


Step 1: Install git, GitHub CLI, and uv
=======================================

Follow the section for your operating system only.

macOS
-----

* [ ] Install Homebrew if you don't have it: https://brew.sh
* [ ] Run:

  .. code-block:: bash

     brew install git gh uv

Windows
-------

No administrator rights are needed. You do **not** need WSL2, and you do not
need to open Git Bash. Use PowerShell for everything.

* [ ] Run these three commands in PowerShell:

  .. code-block:: powershell

     winget install --id Git.Git -e
     winget install --id GitHub.cli -e
     winget install --id astral-sh.uv -e

* [ ] **Close PowerShell and open a new window** so the new programs are
  found.

.. note::

   The Git installer also includes a program called Git Bash. You can
   ignore it. Installing Git for Windows is the standard way to get git on
   Windows.

Linux
-----

* [ ] Install git with your package manager, for example:

  .. code-block:: bash

     sudo apt install git        # Debian/Ubuntu
     sudo dnf install git        # Fedora/RHEL

* [ ] Install the GitHub CLI using GitHub's official instructions. The
  version in default distro repositories is often out of date:
  https://github.com/cli/cli/blob/trunk/docs/install_linux.md
* [ ] Install uv:

  .. code-block:: bash

     curl -LsSf https://astral.sh/uv/install.sh | sh

* [ ] Close and reopen your terminal.


Step 2: Install a Managed Python
================================

uv downloads and manages its own copy of Python, so you do not need to
install Python yourself. The same commands work on every platform.

* [ ] Run:

  .. code-block:: bash

     uv python install 3.14

* [ ] Confirm it is installed:

  .. code-block:: bash

     uv python list --only-installed


Step 3: Sign In to GitHub
=========================

* [ ] Run:

  .. code-block:: bash

     gh auth login

* [ ] When prompted, choose:

  * **GitHub.com**
  * **HTTPS**
  * **Login with a web browser**

* [ ] Copy the one-time code shown in the terminal, press Enter, and
  complete the sign-in in your browser.

Choosing HTTPS means you do not need to create SSH keys. The GitHub CLI (gh) always communicates with GitHub's
API over HTTPS using your OAuth token or Personal Access Token anyway.


Step 4: Tell git Who You Are
============================

* [ ] Run, replacing the placeholders with your own details:

  .. code-block:: bash

     git config --global user.name "Your Name"
     git config --global user.email "you@example.com"

.. tip::

   If you prefer not to expose your email address in commits, use the
   ``noreply`` address shown in your `GitHub email settings <https://github.com/settings/emails>`_ page.
   Scroll down to the **Keep my email addresses private** option and turn it on. GitHub will then show a
   private address you can use for commits. The address has the form ``ID+username@users.noreply.github.com``.


Step 5: Verify Everything
=========================

* [ ] Run:

  .. code-block:: bash

     git --version
     gh auth status
     uv --version
     uv python list --only-installed

* [ ] ``git --version`` prints a version number
* [ ] ``gh auth status`` says you are logged in to github.com
* [ ] ``uv --version`` prints a version number
* [ ] ``uv python list --only-installed`` shows a Python 3.14 entry

If any check fails, copy the full terminal output and send it to the
instructors before class.


Troubleshooting
===============

``command not found`` or "is not recognized"
   Close your terminal completely and open a new one. Installers update your
   PATH only for new terminal windows.

``winget`` is not available or is blocked (Windows)
   Use the standalone installers instead: Git for Windows
   (https://git-scm.com/download/win) and the GitHub CLI
   (https://cli.github.com). Install uv from PowerShell with:

   .. code-block:: powershell

      powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

``brew`` is not available (macOS)
   Install Homebrew from https://brew.sh, then repeat Step 1.

Installation blocked on a managed laptop
   Contact your IT department.


Done
====

* [ ] Every check in Step 5 passed
