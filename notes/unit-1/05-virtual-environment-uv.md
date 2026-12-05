# Virtual Environment & uv

> Unit 1 · Start Here: GenAI Basics · Lesson 5  
> 🌐 [Read this lesson on the site with all diagrams](https://genai-notes.vercel.app/virtual-environment-uv/)

## What Is a Virtual Environment?

> **Definition.** A **virtual environment** is a private folder of Python packages for one project. When it is active, Python uses only the packages inside it, and everything you install goes inside it too.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/virtual-environment-uv/).

## What Is Inside the Folder?

The folder is named `.venv` and it sits inside your project.

```text
your-project/
├── .venv/
│   ├── Scripts/            python and the activate script
│   ├── Lib/site-packages/  the packages you install
│   └── pyvenv.cfg
├── requirements.txt
└── your code files
```

> **Installed packages live in the folder.** `pip install` and `uv pip install` put them in `Lib/site-packages` inside `.venv`, not on your computer.

> **Activate switches the project on.** It tells the terminal to use the Python and packages of this folder. `(.venv)` appears in the terminal line.

> **It can be thrown away.** Delete the folder and create it again from requirements.txt. Nothing is lost.

> **On macOS and Linux,** `Scripts` is named `bin` and `Lib` is named `lib`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/virtual-environment-uv/).

## Package Managers: pip and uv

A package manager downloads and installs Python packages for you. There are two to know.

| Tool | Comes with Python? | Install a package |
|---|---|---|
| pip | Yes, already installed | `pip install package` |
| uv | No, a one-time download | `uv pip install package` |

> **uv does the same job as pip, and faster.** Every uv command in these notes has a pip twin, so pip works too.

> **We use uv.** The commands that follow are uv commands.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/virtual-environment-uv/).

## Install uv

uv is a one-time download. You do it once per computer.

```text
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS and Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or, with pip (any system)
pip install uv
```

> **Close the terminal and open a new one** after installing, so that the `uv` command is found.

> **Check it worked:** `uv --version` prints the version number.

> **Windows has WinGet?** This also works: `winget install --id=astral-sh.uv -e`

> **Installation guide:** [docs.astral.sh/uv/getting-started/installation ↗](https://docs.astral.sh/uv/getting-started/installation/)

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/virtual-environment-uv/).

## Create and Activate

Every project gets its own environment. Create it, then switch it on.

```text
uv venv
.venv\Scripts\activate
```

> **uv venv** creates the `.venv` folder inside the project.

> **activate** switches it on. `(.venv)` appears at the start of the terminal line.

> **On macOS and Linux,** activate with `source .venv/bin/activate`.

> **When you finish,** type `deactivate`.

> **Not active?** Packages go to the computer's Python, and the project cannot find them. Always check for `(.venv)` before you install or run.

> **Windows says scripts are disabled?** Run this once, then activate again: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/virtual-environment-uv/).

## What Is requirements.txt?

A plain text file that lists the packages a project needs, one on each line.

```text
mistralai
google-genai
python-dotenv
groq
```

```text
uv pip install -r requirements.txt
```

> **requirements.txt** is a list of package names, one on each line. This one belongs to a project that calls LLMs.

> **To install everything in the list,** run this:

> **With pip:** `pip install -r requirements.txt`

> **Share a project with this file,** and anyone can build the same environment.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/virtual-environment-uv/).

## Setup in Three Commands

This is the whole setup for any project. Run it in the project folder.

| Task | uv | pip |
|---|---|---|
| Create the environment | `uv venv` | `python -m venv .venv` |
| Install one package | `uv pip install package` | `pip install package` |
| Install from the file | `uv pip install -r requirements.txt` | `pip install -r requirements.txt` |
| See what is installed | `uv pip list` | `pip list` |
| Save the list to the file | `uv pip freeze > requirements.txt` | `pip freeze > requirements.txt` |

```text
uv venv
.venv\Scripts\activate
uv pip install -r requirements.txt
```

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/virtual-environment-uv/).

## Files to Keep Out of Git

Two things should stay out of Git.

```text
.env
.venv/
```

> **.env** holds your API keys. Never share it.

> **.venv/** is large, and it can be rebuilt from requirements.txt. Share the file, not the folder.

> **Put these two lines** in a file named `.gitignore`.

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/virtual-environment-uv/).

## Documentation

Where to read more.

| Topic | Documentation |
|---|---|
| Install uv | [docs.astral.sh/uv/getting-started/installation ↗](https://docs.astral.sh/uv/getting-started/installation/) |
| uv pip commands | [docs.astral.sh/uv/pip ↗](https://docs.astral.sh/uv/pip/) |
| Virtual environments in uv | [docs.astral.sh/uv/pip/environments ↗](https://docs.astral.sh/uv/pip/environments/) |
| Python venv | [docs.python.org/3/library/venv.html ↗](https://docs.python.org/3/library/venv.html) |
| pip | [pip.pypa.io/en/stable ↗](https://pip.pypa.io/en/stable/) |

> 🖼️ Interactive diagram. [View it on the site](https://genai-notes.vercel.app/virtual-environment-uv/).
