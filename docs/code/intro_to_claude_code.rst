Introduction to Claude Code
===========================

In this section, we will learn about Claude Code, Anthropic's agentic coding tool that lets developers
delegate programming tasks to Claude directly from the command line (or a prompt). It can read and understand a
codebase, edit files, run commands and tests, debug issues, and handle multi-step work like implementing
features or refactoring, all while working in your actual project environment. After completing this section,
students should be able to:

* Describe what Claude Code is and the kinds of tasks it can perform in a software project.
* Install Claude Code (Desktop or CLI)
* Understand the Claude plans
* Understand the UI and Projects.
* Know how to work with models, effort levels, and permission modes.
* Guide and customize the behavior of Claude Code with CLAUDE.md, settings.json, and memory.


What are AI Coding Agents?
--------------------------

An AI coding agent is a system built on a large language model that does more than answer questions or
autocomplete code. Given a goal, it can plan a sequence of steps, use tools such as reading files,
searching a codebase, editing code, and running shell commands, observe the results, and adjust its
approach until the task is done.

This differs from earlier AI coding assistants in a few important ways:

* **Autonomy:** The agent decides which files to open and which commands to run, instead of waiting for you to paste in code.
* **Context:** It works directly in your project, so it sees your real code, configuration, and test results.
* **Feedback loops:** It can run your tests or build, read the errors, and fix its own mistakes.

Because agents can change files and execute commands, you stay in control through permission modes and by
reviewing the changes they make.


Claude Plans
------------

In order to use Claude Code, you must sign in with either a paid Claude subscription
(Pro, Max, Ultra, Team, or Enterprise/Education) or a Claude Console account that bills for API usage.
The free Claude plan does not include Claude Code. The table below summarizes what each plan offers.

+--------------------+------------------------------------+----------------------------------------------+
| Plan               | Claude Code access                 | Usage and limits                             |
+====================+====================================+==============================================+
| Free               | Not included. Needs a paid plan or | n/a. Console accounts bill pay-as-you-go at  |
|                    | a Console (API) account.           | API rates.                                   |
+--------------------+------------------------------------+----------------------------------------------+
| Pro (about $20/mo, | Included. Terminal, supported IDEs | 5-hour session limit plus a weekly limit.    |
| $17/mo annual)     | (VS Code, JetBrains) and the       | Opus included; Fable only via usage credits. |
|                    | desktop app.                       |                                              |
+--------------------+------------------------------------+----------------------------------------------+
| Max 5x / Max 20x   | Included. Same surfaces as Pro,    | 5-hour and weekly limits, much higher than   |
| (from $100/mo)     | aimed at larger codebases and      | Pro, plus a separate weekly Fable limit.     |
|                    | heavier daily use.                 |                                              |
+--------------------+------------------------------------+----------------------------------------------+
| Ultra (about       | Included. Listed on some Anthropic | Highest individual allowance; confirm        |
| $200/mo)           | pages as the top individual tier.  | against the live pricing page.               |
+--------------------+------------------------------------+----------------------------------------------+
| Team (per seat)    | Included with every seat. Premium  | Limits are per member, not pooled. Optional  |
|                    | seats give more usage for heavy    | usage credits for overage.                   |
|                    | users.                             |                                              |
+--------------------+------------------------------------+----------------------------------------------+
| Enterprise         | Included on new and self-serve     | Seat-based or consumption-based, depending   |
|                    | plans. Older plans use Chat +      | on the contract. Admin controls and          |
|                    | Claude Code or Premium seats.      | analytics.                                   |
+--------------------+------------------------------------+----------------------------------------------+
| Console (API)      | Supported by signing in with       | Pay-as-you-go, billed at standard API rates. |
|                    | Console credentials.               |                                              |
+--------------------+------------------------------------+----------------------------------------------+


Installing Claude Code
----------------------

Claude Code is available in four main surfaces, or forms; a Desktop app, a command-line interface (CLI), the web
(https://claude.ai/code) which is also called cloud sessions, and finally extensions for popular editors such
as `VS Code <https://code.visualstudio.com/>`_.  The Desktop app offers a graphical interface and is the
easiest way to get started, while the CLI runs inside your terminal and fits naturally into existing developer
workflows. The web version runs in your browser with nothing to install, and the editor extensions bring Claude
into the IDE you already use. All of them use the same underlying agent, so you can pick whichever suits you best,
or install more than one.

Desktop
~~~~~~~

The Desktop app is the easiest way to get started with Claude Code because it needs no terminal experience. To install it:

1. Download the installer for your operating system from https://claude.com/download (scroll to the bottom). The app is available for macOS and Windows.

.. figure:: images/claude.ai-downloads.png
    :width: 600px
    :align: center

    Claude downloads page

2. Open the downloaded file and follow the prompts to install the app (on macOS, drag Claude into your Applications folder).
3. Launch the app and sign in with your Claude account. **Remember that you need a paid plan or a Console account to use Claude Code.**

.. figure:: images/main-claude-desktop-window.png
    :width: 600px
    :align: center

    Main Claude Desktop window


The Desktop app includes everything it needs to run Claude Code, so you do not have to install the CLI separately.


CLI
~~~

The command-line interface (CLI) runs inside your terminal and fits naturally into existing developer workflows.
To install it on macOS, Linux, or WSL, run the native installer:

.. code-block:: console

    $ curl -fsSL https://claude.ai/install.sh | bash

On Windows, run the following in PowerShell:

.. code-block:: powershell

    irm https://claude.ai/install.ps1 | iex

Once the installation finishes, open a terminal, change into your project directory, and run ``claude``.

.. code-block:: console

    $ cd /path/to/your/project
    $ claude

The first time you start it, you will be prompted to pick your color mode

.. figure:: images/claude-cli-select-mode.png
    :width: 600px
    :align: center

    Claude Code CLI - select mode

and then prompted to sign in with your Claude account or Console credentials.

.. figure:: images/claude-cli-login-with-sub.png
    :width: 600px
    :align: center

    Claude Code CLI - login with subscription

Hitting return here will open up a browser window where you can sign in to your Claude account

.. figure:: images/claude-cli-browser-login.png
    :width: 600px
    :align: center

    Claude Code CLI - browser login

and then authorize the CLI.

.. figure:: images/claude-cli-browser-auth.png
    :width: 600px
    :align: center

    Claude Code CLI - browser authorization

After you approve the request, the browser will confirm that you are logged in and you can return to your
terminal.

.. figure:: images/claude-cli-logged-in.png
    :width: 600px
    :align: center

    Claude Code CLI - back to terminal

Hit return and you will land at the interactive prompt in your terminal, where Claude Code will be ready to use.

.. figure:: images/claude-cli-main-screen.png
    :width: 600px
    :align: center

    Claude Code CLI - main screen

With both the Desktop and CLI versions of Claude Code, the login will be cached for some period of time and then you
will be asked to login again. This is typically around 30 days (even though short-lived access tokens are refreshing
in the background for you more frequently).

Visual Studio Code
~~~~~~~~~~~~~~~~~~

If you are a `VS Code <https://code.visualstudio.com/>`_ user, the Visual Studio Code extension brings Claude
Code into your editor as a graphical panel, with inline diffs, file mentions, and conversation history alongside
your code.

1. Open VS Code and go to the Extensions view (``Cmd+Shift+X`` on macOS or ``Ctrl+Shift+X`` on Windows and Linux).

.. figure:: images/vscode-claude-code-plugin.png
    :width: 600px
    :align: center

    VS Code Extensions view - search for Claude Code


2. Search for "Claude Code" and click **Install** on the extension published by `Anthropic <https://marketplace.visualstudio.com/items?itemName=anthropic.claude-code>`_.
3. Open your project folder, then click the Claude icon in the editor toolbar or sidebar to start a session.

.. figure:: images/vscode-claude-code-sidebar.png
    :width: 600px
    :align: center

    VS Code with Claude Code in the sidebar

The first time you open the panel, you will be prompted to sign in with your Claude account or Console
credentials, just as with the CLI. The extension shares its login and settings with the CLI, so if you have
already authenticated in your terminal you may not need to sign in again. If you prefer to work in the
integrated terminal instead of the graphical panel, you can still run ``claude`` from VS Code's built-in terminal
(``Ctrl + ``` on macOS and ``Ctrl + ``` on Windows and Linux) and the CLI will connect to your editor
automatically.

.. figure:: images/vscode-claude-code-terminal.png
    :width: 600px
    :align: center

    VS Code with Claude Code in the terminal

Also, if you prefer to have Claude Code always use the integrated terminal, you can change the following
setting.

.. figure:: images/vscode-claude-code-set-use-terminal.png
    :width: 600px
    :align: center

    VS Code with Claude Code - Use terminal setting

.. note:: Session handoff between surfaces

   If you would like to use more than one surface, here are some ways to handoff sessions to another:

   +----------------+------------------+------------------------------------+------------------------------------------------------+
   | From           | To               | Command                            | Notes                                                |
   +================+==================+====================================+======================================================+
   | Web (cloud)    | Terminal         | ``claude --teleport`` or           | Same claude.ai account required.                     |
   |                |                  | ``/teleport`` (``/tp``)            |                                                      |
   +----------------+------------------+------------------------------------+------------------------------------------------------+
   | Terminal       | Web (cloud)      | ``claude --cloud "task"``          | Creates a new cloud session. An existing terminal    |
   |                |                  |                                    | session can't be pushed to the web (one-way          |
   |                |                  |                                    | handoff).                                            |
   +----------------+------------------+------------------------------------+------------------------------------------------------+
   | Terminal       | Desktop app      | ``/desktop`` (``/app``), run in    | macOS or x64 Windows, plus a paid subscription.      |
   |                |                  | the CLI                            |                                                      | 
   +----------------+------------------+------------------------------------+------------------------------------------------------+
   | Terminal       | Desktop app      | ``/resume``, run in the Desktop    | Lists terminal sessions to continue in the app       |
   |                |                  | prompt box                         |                                                      |
   +----------------+------------------+------------------------------------+------------------------------------------------------+
   | Desktop app    | Web (cloud)      | "Continue in" menu / "Continue     | Moves a local Desktop session to the cloud; pick it  |
   |                |                  | with Claude Code on the web"       | up from the web or the mobile app.                   |
   |                |                  | button                             |                                                      |
   +----------------+------------------+------------------------------------+------------------------------------------------------+
   | Terminal       | claude.ai /      | ``claude --remote-control`` or     | Not a transfer. The session keeps running on its     |
   |                | mobile (monitor  | ``/remote-control`` (``/rc``)      | original machine, which must stay on with the        |
   |                | only)            |                                    | terminal open.                                       |
   +----------------+------------------+------------------------------------+------------------------------------------------------+
