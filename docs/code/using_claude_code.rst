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
