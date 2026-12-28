---
icon: octicons/stack-16
status: published
---

# :octicons-stack-16: Site Architecture

## Overview

This website is hosted on [GitHub Pages](https://pages.github.com){target="_blank"}.

Contents are created in [Markdown](https://www.markdownguide.org){target="_blank"} and uses [~~Material for MkDocs~~](https://squidfunk.github.io/mkdocs-material/){target="_blank"} [**Zensical**](https://zensical.org){: target="_blank"} as the Static Page Generator to render the Markdown files into [HTML](https://en.wikipedia.org/wiki/HTML){target="_blank"} files.

The source files are stored into a Git repository hosted on GitHub.com and uses [GitHub Action](https://github.com/features/actions){target="_blank"} as automation to build and deploy into GitHub Pages.

## Workflow

``` mermaid
flowchart LR 
    subgraph Local["Local Development"]
        dev([dev])
        markdown[(markdown)]
        dev -->|create/update| markdown
    end

    subgraph Github["GitHub.com"]
        repository[(repository)]
        action[GitHub Action]
        html[(html)]
        pages[GitHub Pages]
    end

    markdown -->|git push| repository
    repository --> action
    action -->|build| html
    html -->|"deploy (publish)"| pages

```

## Directory Structure

```text
📂 .
├── 📂 .github/
│   ├── 🧾 dependabot.yml
│   ├── 📂 skills/
│   │   └── 📂 ste-documentation/
│   │       └── 📝 SKILL.md
│   └── 📂 workflows/
│       └── 🧾 docs.yml
├── 📂 _local-scripts/
│   ├── 💻 run-cspell.sh
│   ├── 💻 start-zensical.sh
│   ├── 💻 update-navigation-zensical-toml.sh
│   ├── 🐍 update_navigation.py
│   └── 💻 upgrade-zensical.sh
├── 📂 docs/
│   ├── 📂 about/
│   │   ├── 📂 page-status/
│   │   ├── 📂 puml/
│   │   └── ... site guides, policies, and status pages
│   ├── 📂 assets/                 # Logo and favicon
│   ├── 📂 blog/
│   │   ├── 📂 posts/              # Blog articles and post metadata
│   │   ├── 🧾 .authors.yml
│   │   ├── 📝 index.md
│   │   └── 📝 tags.md
│   ├── 📂 includes/
│   ├── 📂 javascripts/
│   ├── 📂 overrides/
│   │   └── 📂 partials/
│   ├── 📂 references/
│   ├── 📂 stylesheets/
│   ├── 📂 tech-docs/
│   │   ├── 📂 ai-aug-dev/
│   │   │   └── 📂 github-copilot/
│   │   ├── 📂 devtools/
│   │   │   ├── 📂 ghostty/
│   │   │   ├── 📂 starship/
│   │   │   └── 📂 tmux/
│   │   ├── 📂 os/
│   │   │   ├── 📂 macos/
│   │   │   ├── 📂 nix/
│   │   │   ├── 📂 win/
│   │   │   └── 📂 zsh/
│   │   ├── 📂 platforms/
│   │   │   ├── 📂 github/
│   │   │   ├── 📂 gitlab/
│   │   │   └── 📂 material-mkdocs/
│   │   ├── 📝 index.md
│   │   └── 📝 tags.md
│   └── 📝 index.md
├── 📂 tests/
├── 🐍 main.py
├── ⚙️ pyproject.toml
├── 📝 README.md
├── 🔒 uv.lock
└── ⚙️ zensical.toml
```

File icons: 🧾 YAML, 💻 shell script, 🐍 Python, 📝 Markdown, ⚙️ TOML, 🔒 lockfile.

- `docs/` contains the Markdown source, media, styles, scripts, and template
  overrides used to build the site.
- `docs/tech-docs/` groups technical documentation by topic. Each topic can
  contain `explanation/`, `how-to/`, `reference/`, and `tutorial/` sections;
  section and topic `index.md` files provide their landing pages.
- `_local-scripts/` contains helper scripts for local development and
  maintenance. `tests/` contains automated tests for project utilities.
- `zensical.toml` configures the site and its navigation. `pyproject.toml` and
  `uv.lock` define the Python project and its locked dependencies.
- `.github/skills/` contains repository-specific GitHub Copilot skills.
- `.github/workflows/docs.yml` builds and deploys the site. Zensical writes the
  generated site to `site/`; that output is not the Markdown source tree.
