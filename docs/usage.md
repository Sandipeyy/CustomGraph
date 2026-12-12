# Running CustomGraph

## Requirements

- Python 3.10+
- Git installed and available on PATH
- A GitHub account if you plan to publish the generated repository

No Python packages need to be installed.

## 1. Configure your Git identity

Use the name and verified email associated with your GitHub account:

~~~bash
git config --global user.name "Your Name"
git config --global user.email "verified-email@example.com"
~~~

## 2. Preview first

~~~bash
python customgraph.py --year 2025 --text "SANDIP"
~~~

Check the seven output rows before building.

## 3. Build locally

~~~bash
python customgraph.py --year 2025 --text "SANDIP" --commits 10 --build
~~~

The generated repository is created in customgraph-output. Pick another path with --out if that folder already exists.

## 4. Publish

Create a new empty repository on GitHub, then run:

~~~bash
python customgraph.py --year 2025 --text "SANDIP" --commits 10 --build --remote https://github.com/USERNAME/graph-art.git --push
~~~

Do not use the CustomGraph source repository as the remote.

## Notes

- One active pixel represents one date.
- --commits sets the number of commits for each active date.
- The allowed range is 1–50 commits per date.
- Builds are limited to 10,000 commits.
- Commit author email must be verified on GitHub.
- GitHub contribution display is subject to GitHub's contribution rules.
