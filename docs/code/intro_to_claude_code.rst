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


The UI and Projects
-------------------

For the purposes of this workshop, we will be using the Desktop version of Claude Code. This version is easy to
setup and provides a visual interface for reviewing changes, managing multiple sessions side by side, and
approving actions without having to remember any commands. In addition, it also provides a built-in web browser,
file browser, and an integrated terminal, all without leaving the interface. This version will be better suited
to those unfamiliar or uncomfortable with the terminal.

Once the app is open and you select the ``Code`` tab, you will see a sidebar listing your sessions, grouped by
the project folder each one was started in. Selecting a project from the sidebar lets you resume earlier work
or start a fresh session scoped to that directory. If this is the first time opening the app, the sidebar will
most likely be empty, so you will need to add a project folder before starting your first session.

.. figure:: images/claude-desktop-code-tab.png
    :width: 600px
    :align: center

    Claude Desktop - Code tab with an empty project sidebar

What are sessions?
~~~~~~~~~~~~~~~~~~

A **session** is a single conversation with Claude that is tied to a specific project folder. Each session keeps
its own history, context, and file changes, so you can work on several tasks at once without them interfering
with one another. Closing the app does not delete a session; you can find it in the sidebar later and pick up
right where you left off.

Because every session is scoped to the folder it was started in, Claude reads and edits files within that project
by default. This keeps your work organized and limits the impact of any change Claude makes. A project can have
many sessions.

.. note:: Session types

   Sessions can run in different environments. A **local** session runs on your own machine and has direct
   access to your project files, while a **remote** session runs on cloud infrastructure or an SSH remote host
   and keeps going even if your computer is turned off. In this case, the project files are remote as well.
   For this workshop, we will only use local sessions.

Projects
~~~~~~~~

Projects are the folders that sessions are scoped to. A project can be an existing codebase, a folder of
documents, or an empty directory you create for a new idea. Each project appears as a group in the sidebar,
and every session started in that folder is listed beneath it.

To add a project, start a new session and choose the folder you want Claude to work in using the file browser.
Once added, the project stays in the sidebar so you can return to it at any time.

.. tip:: Choosing a project folder

   Pick a folder that contains only the files related to the task at hand. Avoid broad locations such as your
   home directory or ``Documents`` folder, since Claude can access everything inside the project and a narrower
   scope makes its changes easier to review.

With the ``+ New`` option selected in the left sidebar, click the ``Choose folder`` button at the bottom of the
prompt box (or the ``Choose a folder to work in`` link in the center of the screen) to open the file browser.
Navigate to the folder you want to work in, or create a new empty folder for this workshop, and click ``Open``
to confirm your choice.

.. figure:: images/claude-desktop-open-project-folder.png
    :width: 600px
    :align: center

    Claude Desktop - Choose a project folder

Once the folder is selected, it appears in the prompt box and the sidebar, and you are ready to type your first
prompt. Claude will use that folder as its working directory for the whole session.

Other UI Elements
~~~~~~~~~~~~~~~~~

In the upper right corner of the app window, you will find a sidebar button. This opens up the right sidebar which
gives you access to the Changes window, web browser, files browser, and the integrated terminal.

.. figure:: images/claude-desktop-right-sidebar.png
    :width: 600px
    :align: center

    Claude Desktop - right sidebar

Of course, at the bottom of the window is the prompt box where most of your interaction with Claude will
take place. Type your request in plain language and press ``Enter`` to send it (use ``Shift-Enter`` if you
want to send multi-line prompts).

.. figure:: images/claude-desktop-prompt-box.png
    :width: 600px
    :align: center

    Claude Desktop - prompt box


Models, Effort, and Permission Modes
------------------------------------

At the bottom of the prompt box you will find several controls that shape how Claude works on your request.
From left to right, these let you choose the **model**, set the **effort** level, and pick a **permission mode**
for the session.

Model
~~~~~

The model selector determines which Claude model handles your requests. Larger models are better suited to
complex, multi-step work such as refactoring a codebase or debugging a subtle problem, while smaller models
respond faster and are a good fit for quick questions and simple edits.

Click the model name in the prompt box to see the available options. You can switch models between prompts
without starting a new session, so it is easy to begin with a faster model and move to a more capable one
if the task turns out to be harder than expected. Here we see six models starting from Haiku 4.5 at the bottom
up to Opus 5.5 at the top of the list. For this workshop, Sonnet 5.5 is a good default because it balances
speed and capability, and you can always move up to Opus 5.5 if a task proves too difficult.

.. figure:: images/claude-desktop-select-model.png
    :width: 600px
    :align: center

    Claude Desktop - select model

The table below summarizes the current models.

.. list-table:: Current Claude models (USD, standard rates). Input, Output, Cache read $ per MTok.
   :header-rows: 1
   :widths: 16 10 10 10 10 32

   * - Model
     - Input
     - Output
     - Cache read
     - Context window
     - Best for
   * - Claude Fable 5.2 (``claude-fable-5-2``)
     - $8
     - $40
     - $0.20
     - 1M
     - Demanding reasoning and long-horizon agentic work. Use it when Opus 5.5 at higher effort still falls short on your evals.
   * - Claude Opus 5.5 (``claude-opus-5-5``)
     - $4
     - $20
     - $0.20
     - 1M
     - Long-running agentic coding and knowledge work. Anthropic's suggested starting point for most workloads.
   * - Claude Sonnet 5.5 (``claude-sonnet-5-5``)
     - $2
     - $10
     - $0.10
     - 1M
     - The best combination of speed and intelligence. A good default for production workloads where latency and cost matter.
   * - Claude Haiku 5.5 (``claude-haiku-5-5``)
     - $0.10 (prompts up to 100K); $0.50 (over 100K)
     - $0.50 (up to 100K); $2.50 (over 100K)
     - $0.01 (up to 100K); $0.05 (over 100K)
     - 1M
     - High-volume, latency-sensitive tasks such as classification, extraction, and routing.
   * - Claude Opus 5
     - $5
     - $25
     - $0.50
     - 1M
     - Previous-generation Opus. Opus 5.5 is cheaper per token, so this is mainly relevant if you're pinned to it.
   * - Claude Sonnet 5
     - $2
     - $10
     - $0.20
     - 1M
     - Previous-generation Sonnet at the same base price as Sonnet 5.5, but with a higher cache-read price. Sonnet 5.5 is the better pick for new work.
   * - Claude Haiku 4.5
     - $1
     - $5
     - $0.10
     - 200K
     - Older small model with a smaller context window and 64K max output. Haiku 5.5 is cheaper per token for prompts up to 100K.

.. note:: Fable

   Fable is available on all the Claude paid plans (Pro, Max, Ultra, Team, and Enterprise). Among the current
   UT Austin `Claude EDU plans (Campus, Standard, Standard HIPAA, Premium, and Premium HIPAA) <https://cloud.wikis.utexas.edu/wiki/spaces/AIStudioPublic/pages/1417707854/Plans+and+Offerings>`_,
   it is only available with the Claude EDU Premium plan.


Effort
~~~~~~

Most current Claude models accept an **effort** setting that controls how much thinking (plus checking its work)
and token spend the model applies to a task. Lower effort levels favor speed and cost, while higher levels give
the model room to reason more carefully on difficult problems. For this workshop, the default/recommended effort
level (medium) is a sensible starting point. If results fall short, try raising the effort before moving to a
larger model, since that is often a cheaper fix than switching from Sonnet 5.5 to Opus 5.5.

.. figure:: images/claude-desktop-select-effort.png
    :width: 600px
    :align: center

    Claude Desktop - select effort


Permission Modes
~~~~~~~~~~~~~~~~

Claude Desktop's Code tab lets you choose a **permission mode** that controls how much Claude can do on its own
before it stops to ask for your approval. The mode determines whether Claude asks before it edits files,
runs shell commands, or takes other actions on your computer.

+-----------------------+------------------------------------------------+--------------------------+----------------------------------------------+
| Mode                  | What runs without asking                       | Best for                 | Recommendation                               |
+=======================+================================================+==========================+==============================================+
| ``auto``              | Everything, with background safety checks. A   | Long tasks, reducing     | Recommended for long tasks you trust the     |
|                       | separate classifier model reviews actions and  | prompt fatigue           | general direction of. It's the built-in      |
|                       | blocks risky ones, such as curl piped to bash, |                          | starting mode in terminal and VS Code        |
|                       | force pushes, production deploys, and sending  |                          | sessions on Claude Code v2.1.283 or later.   |
|                       | sensitive data to external endpoints.          |                          | It reduces prompts but doesn't guarantee     |
|                       |                                                |                          | safety, so don't rely on it for sensitive    |
|                       |                                                |                          | operations.                                  |
+-----------------------+------------------------------------------------+--------------------------+----------------------------------------------+
| ``manual``            | File reads inside your working directories and | Sensitive work,          | Recommended for sensitive work and           |
|                       | other actions that need no approval, such as   | unfamiliar code          | unfamiliar code. The safest interactive      |
|                       | starting a subagent. Prompts before most file  |                          | mode.                                        |
|                       | edits, shell commands, and network access.     |                          |                                              |
+-----------------------+------------------------------------------------+--------------------------+----------------------------------------------+
| ``acceptEdits``       | Reads, file edits, and common filesystem       | Iterating on code you're | Recommended when you review changes          |
|                       | commands (``mkdir``, ``touch``, ``rm``,        | reviewing                | afterward, in your editor or with git diff,  |
|                       | ``rmdir``, ``mv``, ``cp``, ``sed``) inside     |                          | instead of approving each edit.              |
|                       | your working directory. Other Bash commands,   |                          |                                              |
|                       | out-of-scope paths, and protected paths still  |                          |                                              |
|                       | prompt.                                        |                          |                                              |
+-----------------------+------------------------------------------------+--------------------------+----------------------------------------------+
| ``plan``              | Reads, plus exploratory shell commands. Claude | Exploring a codebase     | Recommended as a first step on unfamiliar    |
|                       | researches and writes a plan, and edits stay   | before changing it       | code. Approving the plan switches to another |
|                       | blocked until you approve it. When auto mode   |                          | mode.                                        |
|                       | is available, a classifier reviews shell       |                          |                                              |
|                       | commands instead of prompting you.             |                          |                                              |
+-----------------------+------------------------------------------------+--------------------------+----------------------------------------------+
| ``bypassPermissions`` | Everything. Disables prompts and safety        | Isolated containers and  | Not recommended outside isolated containers  |
|                       | checks, including writes to protected paths.   | VMs only                 | or VMs. It offers no protection against      |
|                       | Deny rules, ask rules, and recognized          |                          | prompt injection or unintended actions, and  |
|                       | critical-path rm commands still apply.         |                          | the docs point to auto mode instead.         |
+-----------------------+------------------------------------------------+--------------------------+----------------------------------------------+

For this workshop, start with the **auto** mode (the default), which lets Claude work through long tasks without
prompting you for every action while a separate classifier model blocks risky ones. If you are working with
sensitive data or unfamiliar code, switch to **manual** so you approve each potentially impactful action
yourself. Avoid **bypassPermissions** unless you are working in an isolated container or VM, since Claude could
then modify or delete files without confirmation. In general, auto mode does better than manual at catching
dangerous commands because of human prompt fatigue.

.. figure:: images/claude-desktop-select-permission-mode.png
    :width: 600px
    :align: center

    Claude Desktop - select permission mode


Additional Resources
--------------------

* `Claude Code Docs <https://code.claude.com/docs/en/overview>`_
* `Claude Code Permission Modes <https://code.claude.com/docs/en/permission-modes>`_
* `Claude Code Subscription Plan Pricing <https://claude.com/pricing>`_
* `VS Code <https://code.visualstudio.com/>`_
