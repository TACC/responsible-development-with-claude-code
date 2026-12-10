Using Claude Code with a Python Project
=======================================

In this section, we will use Claude Code to explore, modify, and test an existing Python project. We will
start by pointing Claude Code at a small codebase and asking it to explain the structure, then move on to
refactoring the code, building and running the test suite, and reviewing the resulting diffs before accepting
them. After completing this section, students should be able to:

* Use Claude Code to work with an existing project.
* Integrate the code with GitHub.
* Write effective prompts that give Claude Code enough context to make accurate, targeted changes.
* Guide and customize the behavior of Claude Code with CLAUDE.md and settings.json.
* Write unit tests.
* Go through the build/debug/test cycle.
* Refactor the code.

Getting Started
---------------

Grab the Python Code
~~~~~~~~~~~~~~~~~~~~

We will work with a small Python-based command-line project called **mini-todolist** that is hosted on GitHub.
Rather than cloning it directly, you will first make your own copy, called forking, so that you can push
changes later in the section.

* [ ] Fork the repository and clone your fork in one step:

  .. code-block:: console

    $ mkdir $HOME/claude-workshop
    $ cd $HOME/claude-workshop
    $ gh repo fork tacc/mini-todolist --clone
    ✓ Created fork eriksf/mini-todolist
    Cloning into 'mini-todolist'...
    remote: Enumerating objects: 46, done.
    remote: Counting objects: 100% (46/46), done.
    remote: Compressing objects: 100% (31/31), done.
    remote: Total 46 (delta 18), reused 31 (delta 6), pack-reused 0 (from 0)
    Receiving objects: 100% (46/46), done.
    Resolving deltas: 100% (18/18), done.
    From github.com:tacc/mini-todolist
     * [new branch]      add-pytest-cov    -> upstream/add-pytest-cov
     * [new branch]      add-settings      -> upstream/add-settings
     * [new branch]      fix-ruff-settings -> upstream/fix-ruff-settings
     * [new branch]      main              -> upstream/main
    ✓ Cloned fork
    ! Repository tacc/mini-todolist set as the default repository. To learn more about the default repository, run: gh repo set-default --help
    $ cd mini-todolist
    $ ls -a
    ./  ../  .claude/  .git/  .gitignore  .python-version  CLAUDE.md  pyproject.toml  README.md  src/  uv.lock
    $ git remote -v
    origin  git@github.com:eriksf/mini-todolist.git (fetch)
    origin  git@github.com:eriksf/mini-todolist.git (push)
    upstream        git@github.com:tacc/mini-todolist.git (fetch)
    upstream        git@github.com:tacc/mini-todolist.git (push)

* [ ] Create a new branch called ``dev`` for your work so that the original ``main`` branch stays clean:

  .. code-block:: console

    $ git switch -c dev
    Switched to a new branch 'dev'

* [ ] Confirm that you are on the new ``dev`` branch and that the working tree is clean:

  .. code-block:: console

    $ git status
    On branch dev
    nothing to commit, working tree clean

* [ ] Create the virtual environment (which will live in the current directory and be named ``.venv``) and install the dependencies:

  .. code-block:: console

    $ uv sync
    Using CPython 3.14.10
    Creating virtual environment at: .venv
    Resolved 10 packages in 13ms
          Built mini-todolist @ file:///Users/erik/claude-workshop/mini-todolist                                                                     Prepared 1 package in 16ms
    Installed 9 packages in 15ms
     + coverage==7.18.0
     + iniconfig==2.3.1
     + mini-todolist==0.1.0 (from file:///Users/erik/claude-workshop/mini-todolist)
     + packaging==26.4
     + pluggy==1.7.0
     + pygments==2.21.0
     + pytest==9.2.0
     + pytest-cov==7.1.0
     + ruff==0.17.6
    $ ls -a
    ./  ../  .claude/  .git/  .gitignore  .python-version  .venv/  CLAUDE.md  pyproject.toml  README.md  src/  uv.lock

* [ ] Confirm that the app works by running it with the **--help** option:

  .. code-block:: console

    $ uv run mini-todolist --help
    usage: mini-todolist [-h] [--path PATH] {add,list,priority,done,reopen} ...

    A minimal todo list.

    positional arguments:
      {add,list,priority,done,reopen}
        add                 add a new todo
        list                list todos by descending priority
        priority            change a todo's priority
        done                mark a todo as done
        reopen              mark a todo as open again

    options:
      -h, --help            show this help message and exit
      --path PATH           CSV file to store todos (default: /Users/erik/.mini-todolist.csv)

If it outputs the above, you have a working baseline.

Open the Project in Claude Code Desktop
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Now that we have the project code and it's ready to work on, let's open it in Claude Code Desktop so we can
start making changes with Claude's help. Launch the Claude Code Desktop app, choose the **Code** tab in the
upper-left sidebar, and select the folder menu below the prompt in the main panel (or **Choose a folder to work in**
in the center of the main panel) and choose **Open a folder**.

.. figure:: images/claude-desktop-select-folder.png
    :width: 600px
    :align: center

    Claude Desktop - open a folder


Navigate to the folder where you cloned the project in the file browser and select the ``mini-todolist``
directory as your working folder so that Claude can see the project files and click **Open**.

.. figure:: images/claude-desktop-choose-project-folder.png
    :width: 600px
    :align: center

    Claude Desktop - choose the project folder

If this is the first time opening this folder in Claude Code Desktop, you will be asked whether you trust the
files in this folder. Review the prompt and click the **Trust workspace** button.

.. figure:: images/claude-desktop-trust-folder.png
    :width: 600px
    :align: center

    Claude Desktop - trust the workspace

Now we're ready to get to work!

Guiding Claude Code
-------------------

Claude Code works best when you give it clear, specific instructions and the context it needs to do the job well.
In this section, we'll look at two ways to guide Claude: the project's ``CLAUDE.md`` file, which gives Claude
standing instructions every time it works in this folder, and the ``settings.json`` file, which controls which
tools Claude is allowed to use and which commands it can run without asking for your permission.

CLAUDE.md
~~~~~~~~~

Let's start with ``CLAUDE.md``. Since Claude reads this file at the beginning of each session, it is the right
place to record things you would otherwise have to repeat, such as how to run the tests, which linter to use,
and any coding conventions the project follows. A ``CLAUDE.md`` file can exist at many levels or scopes.

.. list-table:: CLAUDE.md scopes and load order in Claude Code
   :header-rows: 1
   :widths: 8 18 42 16 26

   * - Order
     - Scope
     - Location
     - Shared with
     - Typical use
   * - 1
     - Managed policy
     - | macOS: ``/Library/Application Support/ClaudeCode/CLAUDE.md``
       | Linux/WSL: ``/etc/claude-code/CLAUDE.md``
       | Windows: ``C:\Program Files\ClaudeCode\CLAUDE.md``
     - All users in the organization
     - Company coding standards, security and compliance requirements
   * - 2
     - User
     - ``~/.claude/CLAUDE.md``
     - Just you (all projects)
     - Personal style preferences, tooling shortcuts
   * - 3
     - Project (ancestors)
     - ``./CLAUDE.md`` or ``./.claude/CLAUDE.md``, plus the same files in each parent directory above the working directory
     - Team, via version control
     - Project architecture, workflows, shared conventions
   * - 4
     - Local
     - ``./CLAUDE.local.md`` (add to ``.gitignore``)
     - Just you (current project)
     - Sandbox URLs, preferred test data
   * - On demand
     - Subdirectory
     - ``CLAUDE.md`` files in directories *below* the working directory
     - Team, via version control
     - Component-specific instructions; loaded only when Claude reads files there

When Claude loads these files, they are concatenated into the context, not overridden. Also, Claude treats
these instructions as guidance or context, not enforced configuration.

We've included a project-level ``CLAUDE.md`` in the GitHub repository that you just downloaded above. Let's
take a look at it so you can see what guidance Claude will start with each time it works in this folder. Click
the right sidebar button at the upper-right of the Claude Code Desktop window to open the sidebar, then choose
the **Files** button to display the project's file tree. Finally, click on ``CLAUDE.md`` to display it.

.. figure:: images/claude-desktop-file-tree-claudemd.png
    :width: 600px
    :align: center

    Claude Desktop - view the CLAUDE.md file

Notice that the file is short and focused. It describes what the project's tech stack and tooling is, lists the
commands for interacting with the project with `uv <https://docs.astral.sh/uv/>`_, and notes a few coding and
CLI conventions. Keeping ``CLAUDE.md`` concise matters, because the whole file is loaded into Claude's context
at the start of every session, and shorter, more specific instructions tend to be followed more reliably than
long, vague ones.

This file is simple markdown and you can edit this file at any time, either by hand or by asking Claude to
update it. Changes take effect the next time you start a new session in this folder. In fact, Claude Code has
a slash-command, ``/init``, which analyzes your codebase and generates a starter ``CLAUDE.md`` for you (if it
already exists, it will add to it), capturing codebase documentation, build and test commands, key directories,
and conventions it discovers. Let's run this slash-command and see what it discovers and documents about this
project.

.. figure:: images/claude-desktop-claudemd-changes-after-init.png
    :width: 600px
    :align: center

    Claude Desktop - view the CLAUDE.md changes after running /init

Notice how ``/init`` added new sections to the existing file, such as a required header, some more commands,
notes about testing, and the architecture of the application. Review these additions carefully before you rely
on them. If you want to see the full file now, go back to the file tree in the right sidebar and view it there.

Since Claude Code was in ``auto`` mode, it made the change directly without stopping to ask for your approval
first. It just made the changes, described what it did, and pointed you to a diff of the file. If you'd rather
review each edit before it's applied, switch to ``manual`` mode before running ``/init``, and Claude will show
you the proposed changes and wait for you to accept or reject them.

.. note:: AGENTS.md

   ``AGENTS.md`` is a cross-tool standard that is read by many different coding agents (OpenAI Codex,
   GitHub Copilot, Gemini CLI, etc) in addition to Claude Code. Claude Code reads ``CLAUDE.md`` rather
   than ``AGENTS.md``, so if your project already has an ``AGENTS.md`` file, create a ``CLAUDE.md`` that
   imports it with ``@AGENTS.md`` on its own line. That way both Claude Code and the other tools share a
   single set of instructions, and you only have to maintain them in one place.


settings.json
~~~~~~~~~~~~~

Unlike ``CLAUDE.md`` which is used as guidance, Claude Code's ``settings.json`` file isn't read by the model
as instructions. It is a structured JSON configuration file that controls how the Claude Code application
itself behaves, covering things like permission rules (which tools and commands are allowed, require approval,
or are denied), environment variables, hooks, and your default model. Just like ``CLAUDE.md``, settings can live
at several levels.

.. list-table:: Claude Code settings scopes, highest to lowest precedence
   :header-rows: 1
   :widths: 10 14 38 20 18

   * - Precedence
     - Scope
     - Location
     - Applies to
     - Shared with team?
   * - 1 (highest)
     - Managed
     - Server-managed settings (claude.ai console), MDM plist / registry
       policy, or a system-level ``managed-settings.json``
     - All users on the machine
     - Yes (deployed by IT)
   * - 2
     - Command line
     - CLI arguments (not a file)
     - The current session only
     - No
   * - 3
     - Local
     - ``.claude/settings.local.json``
     - You, in this repository only
     - No (gitignored)
   * - 4
     - Project
     - ``.claude/settings.json``
     - All collaborators on the repository
     - Yes (committed to git)
   * - 5 (lowest)
     - User
     - ``~/.claude/settings.json``
     - You, across all projects
     - No

When Claude Code loads these files, if a key exists in more than one scope, the one in the higher-precedence
scope wins. For example, a value in ``.claude/settings.local.json`` overrides the same key in
``.claude/settings.json``, which in turn overrides ``~/.claude/settings.json``. Array settings, such as the
lists of permission rules, are combined across scopes rather than replaced, and a ``deny`` rule at any level
takes priority over an ``allow`` rule. Managed settings sit at the top of the hierarchy, so policies deployed
by IT cannot be overridden by individual users or projects. This makes the managed scope the right place for
restrictions that must always apply, such as denying access to sensitive files or blocking certain commands.

We've included a project-level ``settings.json`` in the GitHub repository that was downloaded above. Here's a
simplified version of that file, trimmed down to just a handful of settings, as an example below to show how
these pieces fit together.

.. code-block:: json

  {
    "$schema": "https://json.schemastore.org/claude-code-settings.json",
    "model": "claude-sonnet-5-5",
    "permissions": {
      "defaultMode": "auto",
      "allow": [
        "Bash(git status)",
        "Bash(git diff *)"
      ],
      "ask": [
        "Bash(git commit *)",
        "Bash(git push *)"
      ],
      "deny": [
        "Read(./.env)",
        "Read(./.env.*)",
      ]
    },
    "env": {
      "PYTHONDONTWRITEBYTECODE": "1"
    }
  }

Let's take a look at what each section of this file does. The ``permissions`` block holds three lists of
rules: ``allow`` rules run without prompting, ``ask`` rules pause for your approval each time, and ``deny``
rules are blocked outright, which is why reading ``.env`` files is off limits here. The ``env`` block sets
environment variables for every session, and the ``model`` key picks the default model.

In order to take a look at the current project ``settings.json``, click the right sidebar button at the
upper-right of the Claude Code Desktop window to open the sidebar, then choose the **Files** button to display
the project's file tree. Finally, click on the ``.claude`` folder to expand it, then click ``settings.json`` to
open the file in the viewer pane. Compare what you see there with the simplified example above.

.. figure:: images/claude-desktop-file-tree-settingsjson.png
    :width: 600px
    :align: center

    Claude Desktop - view the .claude/settings.json file

When looking at the real, project-level settings, you can see that the common project commands are spread
across the three permission levels; safe, read-only or status commands like checking the repository status
or viewing a diff are allowed to run without prompting, commands that change state, such as committing or pushing,
ask for your approval each time, and anything that could expose secrets or mess with the repository, like
reading ``.env`` files, is denied outright. When Claude checks a tool call, it evaluates the rules in order of
strictness and first match wins:

1. **Deny** rules are checked first. If a tool call matches a ``deny`` rule, it is blocked immediately, and no other rule can override that decision.
2. **Ask** rules are checked next. If a tool call matches an ``ask`` rule, Claude pauses and prompts you for approval before running it.
3. **Allow** rules are checked last. If a tool call matches an ``allow`` rule, it runs without prompting.

Also, since the permission settings are merged across scopes/levels, the precedence doesn't really matter
for them.

In addition to the permission settings, we have defined a hook, which runs the `Ruff <https://docs.astral.sh/ruff/>`_
linter and formatter. The hook is registered under the ``hooks`` key as a ``PostToolUse`` entry that matches
the ``Edit`` and ``Write`` tools, so every time Claude modifies a Python file, Ruff checks and formats it
automatically. This keeps the code style consistent without you having to remember to run the linter yourself.

Finally, we've added some Python environment variables to the ``env`` key: **PYTHONDONTWRITEBYTECODE** which
prevents Python from writing ``.pyc`` bytecode files and ``__pycache__`` folders into the project, and
**UV_NO_PROGRESS** which disables the animated progress bars that the ``uv`` package manager normally draws,
which keeps the output clean and easy to read when Claude runs ``uv`` commands in a non-interactive session.

Working with the codebase
-------------------------


Additional Resources
--------------------

* `Claude Memory <https://code.claude.com/docs/en/memory>`_
* `Claude Settings <https://code.claude.com/docs/en/settings>`_
* `Claude Hooks <https://code.claude.com/docs/en/hooks>`_
* `uv <https://docs.astral.sh/uv/>`_
* `Ruff <https://docs.astral.sh/ruff/>`_
