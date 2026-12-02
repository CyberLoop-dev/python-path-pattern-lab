<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,100:0F766E&height=170&section=header&text=Python%20Path%20Pattern%20Lab&fontSize=34&fontColor=F8FAFC&animation=fadeIn" width="100%" alt="Animated project header">
</p>
<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=21&duration=2600&pause=700&color=2DD4BF&center=true&vCenter=true&width=760&lines=Compare%20path%20matching%20rules%20before%20using%20a%20glob" alt="Animated project tagline">
</p>
<p align="center">
  <img src="https://img.shields.io/github/license/CyberLoop-dev/python-path-pattern-lab?style=for-the-badge" alt="MIT license">
  <img src="https://img.shields.io/github/languages/top/CyberLoop-dev/python-path-pattern-lab?style=for-the-badge" alt="Top language">
  <img src="https://img.shields.io/github/stars/CyberLoop-dev/python-path-pattern-lab?style=for-the-badge" alt="GitHub stars">
  <img src="https://img.shields.io/github/last-commit/CyberLoop-dev/python-path-pattern-lab?style=for-the-badge" alt="Last commit">
</p>
<p align="center"><img src="assets/mark.svg" width="190" alt="Python Path Pattern Lab project mark"></p>

## 🧭 Overview

A small standard-library CLI that applies the same pattern to a list of POSIX-style paths using `fnmatch.fnmatchcase` and `PurePosixPath.match`. It makes differences around separators and recursive patterns visible without touching the filesystem.

## ✨ Features

- 🧭 Compare two matching APIs against identical paths.
- 🔎 Normalize Windows separators for repeatable cross-platform examples.
- 📋 Print a compact match matrix and a summary count.
- 🧪 Use built-in sample paths or provide your own paths on the command line.

## 🖥️ Demo

No hosted demo is published. Run the local examples with the commands below; the tools use only local sample inputs.

## 🚀 Quick Start

```bash
python -m pip install -e .
path-pattern-lab --pattern '**/*.py' src/app.py tests/test_app.py README.md
```
Requires Python 3.10 or newer.

## 🧰 Tech Stack

- **Python 3.10+** — `fnmatch`, `pathlib`, and `argparse`
- **setuptools** — editable package installation
- **No runtime dependencies**

## 📁 Folder Structure

```text
pyproject.toml
src/path_pattern_lab/__init__.py
src/path_pattern_lab/__main__.py
src/path_pattern_lab/cli.py
assets/mark.svg
README.md
LICENSE
.gitignore
```

## 🗺️ Roadmap

- 🧪 Add a mode that reads paths from standard input.
- 📚 Add examples for character classes and case sensitivity.
- 🧾 Add JSON output for scripts.

## 🤝 Contributing

- 🧩 Open an issue with a clear use case or reproducible example.
- 🔧 Keep pull requests focused and document any behavior changes.
- 📝 Prefer small examples that are easy for beginners to run.

## 📄 License

MIT License. See [LICENSE](LICENSE).

<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F766E,100:111827&height=100&section=footer&animation=fadeIn" width="100%" alt="Animated wave footer"></p>
