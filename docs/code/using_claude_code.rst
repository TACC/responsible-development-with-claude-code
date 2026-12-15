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
* Refactor the code (Plan mode).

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

Working with the Codebase
-------------------------

Now that we have everything set up, let's start exploring the project with Claude. We should have a session in
the project folder going since we ran the ``/init`` command (if not, click the **+ New** button in the left
sidebar to start a new session). Even though we already set up the tools we need in the
:ref:`prerequisite-setup` section, it's worth confirming that Claude recognizes them. In the prompt box, type:

.. code-block:: text
    :caption: Claude Code Prompt

    > is my setup OK?

The response from Claude should be a table with seven tests (PASS/FAIL), one for each of the tools and settings
we configured earlier. If any of them show FAIL, there will be suggestions on how to fix them.

.. figure:: images/claude-desktop-check-setup.png
    :width: 600px
    :align: center

    Claude Desktop - check our setup

Wait! How did Claude know about the particular tools we installed and how to check for them? We never listed
them in the prompt. If you were paying close attention to Claude was saying as it was thinking, you might have
seen it mention loading a skill. You can also click on the response text, "Ran a command, ran skill", to expand
it and see the details. You'll find that Claude loaded a skill that describes how to verify the project's setup,
along with the commands it ran to check each tool.

.. figure:: images/claude-desktop-expand-response-tool-calls.png
    :width: 600px
    :align: center

    Claude Desktop - expand response tool calls

Skills are a powerful way to give Claude project-specific knowledge without repeating it in every prompt.
The ``/init`` command generated a ``CLAUDE.md`` file that Claude reads at the start of each session, and the
skill we installed (located in the project codebase at ``.claude/skills/dev-env-preflight``) extends that context
with the exact steps for verifying the tools. Because Claude only loads a skill when it is relevant to your
request, the rest of your conversation stays uncluttered. We will talk about Skills and how to create them in
a later section.

With the setup confirmed, we can move on to the codebase itself. Since the Python code we're working with is
unknown to everyone, let's ask Claude to analyze the project code and tells us about it.  Click in the prompt
box again and type:

.. code-block:: text
    :caption: Claude Code Prompt

    > Explore this project and explain the current architecture, technologies, important folders and how the main pieces connect.

Claude will read the relevant files, using the read-only commands that your ``allow`` rules already permit, and
summarize what it finds. The response is a very detailed and useful description of the project containing a
table of the technologies in use, a project folder layout, a list describing how the pieces of code connect
to each other, a description of the development workflow (even though tests don't exist yet), and finally a
summary of the notable gaps and risks Claude spotted along the way, such as missing tests or undocumented
configuration. Your results will differ slightly from run to run (since LLMs are essentially non-deterministic),
but you should come away with a good mental map of the codebase.

.. figure:: images/claude-desktop-explore-project.png
    :width: 600px
    :align: center

    Claude Desktop - project analysis response


What is the context?
~~~~~~~~~~~~~~~~~~~~

Everything Claude knows about your project during a session lives in its *context window*. This includes the
contents of ``CLAUDE.md``, any skills it has loaded, the files it has read, the commands it has run along with
their output, and every message in the conversation so far. The context window is finite, so as a session grows
longer, older details can get compressed or dropped, and Claude may become less accurate or forgets earlier
instructions.

You can see how much of the window you have used in Claude Code Desktop by looking at the Context section of
the **Activity Panel** on the right of the window (or by typing ``/context`` in the prompt box).

.. figure:: images/claude-desktop-context-widget.png
    :width: 600px
    :align: center

    Claude Desktop - context

With the Sonnet 5.5 model in use, the context window has a limit of 1 million tokens. In the screenshot above,
the widget is showing a limit of 400K (and 19% full) because it is set to auto-compact the context once it
reaches that size, rather than waiting for the full 1 million tokens. Auto-compacting is Claude's way of
summarizing the older parts of the conversation to make room for new work, while keeping key decisions,
code changes, and project state. The auto-compact level can be set in the Context widget itself, or you can
set it in your ``.claude/settings.json`` file using the ``autoCompactWindow`` option. This can also be done
manually by typing ``/compact`` in the prompt box, optionally followed by instructions describing what Claude
should preserve in the summary (for example, ``/compact focus on the architecture findings``). The Context
widget also shows a breakdown of what is using the space, such as the system prompt, memory files, loaded skills,
and the messages in the conversation, so you can tell at a glance where the tokens are going.

Keeping an eye on the context is a good habit. If you are switching to an unrelated task, start a new session
(or use ``/clear`` to start with a fresh context in the same session). The project exploration we just ran is a
good example of why this matters, since reading many files can consume a large portion of the context.

.. important:: Context Rot

    Even when the context window is not full, quality can degrade as a session accumulates stale or irrelevant
    material, such as outdated file contents, abandoned approaches, and long command output. This is sometimes
    called *context rot*. If you notice Claude repeating mistakes, forgetting earlier decisions, or ignoring
    instructions in ``CLAUDE.md``, don't keep pushing in the same session. Run ``/compact`` with instructions
    describing what to keep, or start fresh with ``/clear``  or a new session and restate only what matters.

    .. figure:: images/context-rot.png
        :width: 600px
        :align: center

        Context Rot. Source: `Context Rot in LLM ? Context Engineering <https://medium.com/@neuraldev/context-rot-in-llm-context-engineering-b0cdbf4cde68>`_


Unit tests
~~~~~~~~~~

One of the issues that Claude mentioned in its project analysis was that both the ``README`` and ``CLAUDE.md``
mention tests and running those tests to do verification after making any changes. However, the project does
not actually contain any tests, so there is nothing for Claude to run when it verifies its work. Without a test
suite, instructions like "run the tests after every change" in ``CLAUDE.md`` are misleading and Claude has no
way to catch regressions. Let's ask Claude to create a basic suite of unit tests for the core functionality, and
then update ``CLAUDE.md`` with any new testing information.

.. code-block:: text
    :caption: Claude Code Prompt

    > Add tests for the all the todo commands. Make sure to cover at least the happy path for each one. Also, test what happens when the CSV doesn’t yet exist or if the CSV is malformed. Update @CLAUDE.md with any new testing information.

.. figure:: images/claude-desktop-create-unit-tests.png
    :width: 600px
    :align: center

    Claude Desktop - create unit tests

Claude has explored the existing code and then built a test suite consisting of 22 tests. You should see a
summary of what was added, and the project should now contain a new ``tests/`` directory with test files
covering each todo command, along with fixtures that create temporary CSV files so the tests never touch your
real data. ``CLAUDE.md`` should also have a new section describing how to run the tests (for example,
``uv run pytest``). In this session, Claude also detects an issue with Malformed CSVs crashing with raw python
exceptions and offers to fix it by catching the parsing errors and printing a clean, friendly error message
instead (TodoError). Accept the fix so that the new tests pass and the CLI fails gracefully.

.. figure:: images/claude-desktop-fix-malformed-csv-tests.png
    :width: 600px
    :align: center

    Claude Desktop - fix malformed CSV tests

We've now accepted the fix to the Malformed CSV handling and tests. Now would be a good time to commit our
changes and push them back to GitHub.

.. code-block:: text
    :caption: Claude Code Prompt

    > commit all changes and push to github

Even though we're in ``auto`` mode, Claude is pausing and asking for our confirmation before running this command.
If you remember our discussion of ``settings.json``, one of the permission rules we configured was an ``ask`` rule
for any command that modifies a remote, like ``git push``, since pushing changes affects a remote repository
that other people may depend on. Review the proposed command, and approve the action if everything looks correct.
Once the push completes, open the repository on GitHub and confirm that the new ``tests/`` directory, the
updated ``CLAUDE.md``, and the ``TodoError`` fix all appear in the latest commit.

.. figure:: images/mini-todolist-github-repo-new-commit.png
    :width: 600px
    :align: center

    Mini-todolist GitHub Repo - new commit in dev branch

With the tests, the updated ``CLAUDE.md``, and the ``TodoError`` fix all committed and pushed, our project now
has a safety net. From here on, Claude can run ``uv run pytest`` after each change and catch regressions right
away, which makes the testing instructions in ``CLAUDE.md`` meaningful rather than misleading. Now let's point
our attention at analyzing the code to check for any potential bugs, security issues, or edge cases that might
give us issues. Rather than reading through every file ourselves, we can ask Claude to review the project and
report back on what it finds.

.. code-block:: text
    :caption: Claude Code Prompt

    > Review the todo code for potential bugs, security issues, and edge cases we haven't covered, such as empty descriptions, invalid IDs, or special characters in the CSV. Be specific about each finding and summarize them by severity, but don't change any files yet.

.. figure:: images/claude-desktop-review-code.png
    :width: 600px
    :align: center

    Claude Desktop - review code

We can see that after reviewing the code, Claude has found 8 issues (3 medium and 5 low severity) in the todo
code. Because we asked Claude not to change any files, nothing has been modified yet. Read through each finding
and decide which ones are worth fixing for a small project like this one, since some of the low severity items
may not justify the extra code and tests. After the review, Claude offers to fix issues 1-6 and document the
other ones. Let's go ahead and OK that.

.. figure:: images/claude-desktop-do-suggested-fixes.png
    :width: 600px
    :align: center

    Claude Desktop - fix found issues

Once Claude finishes applying the fixes, it ran ``uv run pytest`` to confirm that the new and existing
tests all pass. These fixes created 15 more tests, bringing the total number to 41. We also now have 100%
coverage with these tests. Take a moment to review the changes it made to the source files and the new tests
it added, and make sure each fix matches the finding it was meant to address. Claude is also offering to commit
and push these changes, let's do that and then verify the latest commit on GitHub.

.. figure:: images/mini-todolist-github-repo-fixes-commit.png
    :width: 600px
    :align: center

    Mini-todolist GitHub Repo - commit with review fixes in dev branch


Plan Mode
~~~~~~~~~

Up until now we've been using Claude in its default mode (auto) or manual mode, where it asks for permission
before editing files or running commands that change our project. That works well for small, well-understood
changes, but for a larger refactor we often want Claude to think through the approach before it touches anything.
This is exactly what **Plan Mode** is for. In Plan Mode, Claude can read files, search the codebase, and ask
clarifying questions, but it cannot modify any files. Instead, it researches the task and presents a step-by-step
plan for you to review, adjust, and approve.

You can cycle through the permission modes by pressing ``Shift+Tab`` until the plan mode indicator appears at
the bottom of the prompt. Alternatively, you can start a new session directly in Plan Mode with
``claude --permission-mode plan``.

At this point, the mini-todolist Python project code is all in one file. That works for a small script, but it
makes the code harder to test and extend, since the file handling, the business logic, and the argument parsing
are all mixed together. Splitting the models, storage, and command-line interface logic into their own modules
is a good candidate for Plan Mode, because the change touches several files and we want to agree on the approach
before Claude edits anything. In addition, we've been working and committing our changes to the ``dev`` branch of
our git repository, but with a large refactor like this one it's a good idea to create a new feature branch, such
as ``refactor-todolist``, before starting. That way the ``dev`` branch stays stable, and if the refactor doesn't
turn out the way we want, we can discard the branch without losing any of the work we've already pushed. If the
refactor is successful, we can then create a pull request and merge the code back into the ``dev`` branch.

Since we've been working in the same session for a while, let's start a new session (click the ``+ New`` button
in the left sidebar), make sure the session is pointed at the ``mini-todolist`` project folder, switch to Plan
Mode (click the Mode menu beneath the prompt box and select **Plan**),

.. figure:: images/claude-desktop-plan-mode.png
    :width: 600px
    :align: center

    Claude Desktop - new session and switch to Plan mode

and use the following prompt:

.. code-block:: text
    :caption: Claude Code Prompt

    > In order to improve readability, testability, and upgradability, refactor the code to split it into models, storage and cli modules. Make sure to also upgrade the tests, documentation, and @CLAUDE.md as well. Do this change in a new git branch called "refactor-todolist" based on the "dev" branch. When the changes are finally tested and validated, create a pull request to merge them back into the "dev" branch.

In this case, Claude didn't need to ask any clarifying questions since the refactor is relatively straightforward.
It has presented its plan, so read it carefully. There are now three options: reject the plan outright, ask Claude
to revise it, or accept the plan and switch to auto mode to implement it.

.. figure:: images/claude-desktop-presenting-plan.png
    :width: 600px
    :align: center

    Claude Desktop - presenting the refactor plan

Let's select "Accept and use auto mode" so Claude will leave Plan Mode and begin implementing the changes,
testing and validating along the way to confirm that nothing breaks. After it is done, it will again ask your
permission to push the ``refactor-todolist`` branch to the remote repository and create the pull request against
the ``dev`` branch. Review the pull request description and the changed files on GitHub, and if everything
looks correct, approve the request so Claude can proceed.

Once Claude is finished, in your browser head over to your GitHub repository
(https://github.com/<user>/mini-todolist) and open the **Pull requests** tab to find the pull request that
Claude created.

.. figure:: images/mini-todolist-pull-requests.png
    :width: 600px
    :align: center

    Mini-todolist GitHub Repo - pull requests

Click on it and look over the summary that Claude provided. If you want, click on the **Files changed** tab to
see the list of changed files and differences one more time.

.. figure:: images/mini-todolist-pull-request-summary.png
    :width: 600px
    :align: center

    Mini-todolist GitHub Repo - pull request summary

If you're satisfied with the result, click on the **Overview** tab, then click the green **Merge pull request**
button, and then click **Confirm merge** when prompted to merge the pull request into the ``dev`` branch.

.. figure:: images/mini-todolist-merge-pull-request.png
    :width: 600px
    :align: center

    Mini-todolist GitHub Repo - merge pull request

Now that the refactored code has been merged into the ``dev`` branch, you can have Claude switch back to your
local project and pull the latest changes so that your local copy matches the remote repository.

.. code-block:: text
    :caption: Claude Code Prompt

    > Now that the pull request has been merged, switch back to the dev branch and pull in the changes

.. figure:: images/claude-desktop-switch-back-to-dev.png
    :width: 600px
    :align: center

    Claude Desktop - switch back to dev branch, pull in changes

The ``refactor-todolist`` branch is no longer needed, and Claude offers to clean it up for you. Let's do that.

.. code-block:: text
    :caption: Claude Code Prompt

    > Yes, let's cleanup the refactor-todolist branch

Claude will ask for permission to do the delete, and then take care of it mentioning that it left the other
remote branches intact.

.. figure:: images/claude-desktop-delete-refactor-branch.png
    :width: 600px
    :align: center

    Claude Desktop - delete the refactor branch


File annotations
~~~~~~~~~~~~~~~~

A final interesting feature of Claude Code Desktop is the ability to annotate files directly in the File or
Diff view and have Claude act on those comments. In the Diff view, this works much like leaving review comments
on a pull request: hover over a line of code, click the comment icon that appears, and type a short note
describing what you would like changed. You can add as many annotations as you need across one or more files,
and when you're done, submit them and Claude will work through each comment in turn, updating the code
accordingly.

This also works in the File view. Let's open it up by clicking in the upper-right corner of Claude to show
the right side panel and then selecting the **Files** tab to browse the project's file tree.

.. figure:: images/claude-desktop-file-viewer.png
    :width: 600px
    :align: center

    Claude Desktop - file viewer

In the file tree, expand the ``src`` folder and click on the file ``cli.py`` which will then open it in the
viewer to the left. Scroll down to the last line after the **main** method and hover over the line number which
will show a blue plus symbol. Click on that blue plus symbol to open a text box allowing you to add a comment.

.. code-block:: text

    > This file doesn't have an if __name__ == "__main__" guard to run the main function. Add it.

After hitting **Enter** in the comment box, your comment is added to the prompt.

.. figure:: images/claude-desktop-comment-added-to-prompt.png
    :width: 600px
    :align: center

    Claude Desktop - comment added to prompt

With that added, have Claude address any added comments and make sure that everything still works.

.. code-block:: text
    :caption: Claude Code Prompt

    > Address my comments and make sure everything still works

Claude will add the guard to ``cli.py`` and then run the application and the tests to confirm that nothing broke.
When it finishes, you can see in the File view that the ``if __name__ == "__main__":`` block has been added to
``cli.py``.

.. figure:: images/claude-desktop-comment-addressed.png
    :width: 600px
    :align: center

    Claude Desktop - comment addressed and main guard added to cli.py

Annotations are a convenient way to give Claude precise, line-level feedback without having to describe where
in the file a change belongs. Whether you leave a comment in the File view or in the Diff view, Claude sees
exactly which line you meant and can act on it directly, which makes this a natural fit for quick fixes and
code review follow-ups.

With the peace of mind knowing that Claude has run all of the tests and linted the code, we can safely commit
this change to the ``dev`` branch and push it to GitHub after allowing the git push command.

.. code-block:: text
    :caption: Claude Code Prompt

    > Commit all changes and push to GitHub

.. figure:: images/claude-desktop-comment-changes-pushed.png
    :width: 600px
    :align: center

    Claude Desktop - comment changes committed and pushed to GitHub


Additional Resources
--------------------

* `Claude Memory <https://code.claude.com/docs/en/memory>`_
* `Claude Settings <https://code.claude.com/docs/en/settings>`_
* `Claude Hooks <https://code.claude.com/docs/en/hooks>`_
* `uv <https://docs.astral.sh/uv/>`_
* `Ruff <https://docs.astral.sh/ruff/>`_
* `Context Rot in LLM ? Context Engineering <https://medium.com/@neuraldev/context-rot-in-llm-context-engineering-b0cdbf4cde68>`_
