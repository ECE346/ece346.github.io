# Jupyter Book Template for GitHub Pages

A simple demo of how to deploy a [Jupyter Book](https://jupyterbook.org/stable/intro.html) static website to [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages) that is automatically built with [GitHub Actions](https://docs.github.com/en/actions).

This repo uses **Jupyter Book 2**, which is built on the [MyST Document Engine](https://mystmd.org/) instead of Sphinx.

Pages are deployed to `<username>.github.io/<repository-name>`. The live example of this demo is at https://usafa-ece.github.io/jupyterbook-template/

- Recommend reading [Table of contents](https://jupyterbook.org/stable/structure/toc.html) for the `toc:` section of `book/myst.yml`
- Recommend reading [Markdown files](https://jupyterbook.org/stable/file-types/markdown.html) in Jupyter Books
- Recommend reading [Configuration reference](https://mystmd.org/guide/frontmatter) for the `book/myst.yml` file

## How it works

This repository uses the strategy of [Publishing from a branch](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site#publishing-from-a-branch) to deploy the static site.

It has two branches:

- `main` which holds the all the Markdown and other files to generate the Jupyter Book. Treat this branch like any other with pushes & pull requests.
- `gh-pages` which is a special branch to GitHub Pages. It is automatically updated with the built HTML files by the Actions. Don't touch this branch!

The book itself is in the `book/` directory. If you change the name of this directory you also must changes it in the `deploy.yml` file.

On every push or pull event to `main` an Action workflow is triggered.
That workflow follows the instructions in `.github/workflows/deploy.yml` to run `jupyter book build --html --ci` from the `book/` directory. After the build creates the HTML files for the static site, the workflow pushes the files to the `gh-pages` branch.

GitHub automatically deploys whatever `index.html` file it finds at the root of `gh-pages` **after** you tell it to do so in settings, see below.

## Usage

This is a template repository, so you can [create your own repository from this template](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template#creating-a-repository-from-a-template).

### Setup

1. Follow the docs to edit your repository settings and tell pages to deploy from `gh-pages` branch. See [Publishing from a branch](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site#publishing-from-a-branch)
2. Use the drop down menu to tell GitHub pages to deploy from `/root` on that branch
3. Manually trigger a workflow on the `main` branch to verify everything is working.
4. Cruise through the `book/myst.yml` to update everything.

![github pages settings](https://user-images.githubusercontent.com/6315292/208469724-203ad297-d4b0-4205-88a3-33988e3d4889.png)

### Modify book content

Making updates to the content can be as simple as adding/editing the Markdown or Jupyter Book YAML files and pushing to `main`. No depenedencies needed!

#### Updating the course schedule

`book/schedule.md` is a **generated file** — don't edit it by hand. Instead, edit `files/course_schedule.xlsx` (columns: `Lsn`, `Topic`, `Reading`, `Due`) and push. `scripts/generate_schedule.py` regenerates `schedule.md` from it automatically as part of the GitHub Actions build, and also runs locally as a pre-commit hook if you have `pre-commit` installed (`pre-commit install` once, then it regenerates on every commit that touches the spreadsheet). To regenerate it manually:

```bash
python scripts/generate_schedule.py
```

#### Preview site before you push

If you want to build the site locally, you need to install Jupyter Book.
This requires Python 3.9 or higher, which you should run in a virtual environment.
Jupyter Book 2 also needs Node.js — if it isn't found, it will offer to install a private copy for itself on first run (no admin rights needed).

To use a virtual environment...

```bash
python3 -m venv env
source env/bin/activate
```

Install requirements

```bash
pip install -r requirements.txt
```

Make whatever changes you want to the site inside the `book/` directory.

Start a live-reloading local preview server

```bash
cd book
jupyter book start
```

This opens the site at `http://localhost:3100` (or similar) and rebuilds automatically as you edit files. Stop it with Ctrl+C.

Alternatively, build a static copy without a live server

```bash
cd book
jupyter book build --html
```

The static files will be located in `book/_build/html/`. These are plain static files, so they must be served over HTTP, not opened directly as `file://` — e.g. `python -m http.server` from that directory.

Note that `_build/` is in the `.gitignore` file because the actions build what is actually deployed.

Once satisfied, push to `main` and github actions will auto-deploy!
