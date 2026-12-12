# CustomGraph

**Create pixel art on your GitHub contribution graph.**

CustomGraph turns text into a seven-row pixel pattern, maps each lit pixel to a date, and can build a separate Git repository containing dated commits for those pixels.

It is a command-line tool. There is no website, backend, database, or third-party Python dependency.

## Preview

~~~bash
python customgraph.py --year 2025 --text "SANDIP"
~~~

The preview prints the contribution pattern and the dates represented by its active pixels. Preview mode does not create commits or change any repository.

## Build the artwork repository

Install Git and Python 3.10 or newer, then configure the Git identity you use with GitHub:

~~~bash
git config --global user.name "Your Name"
git config --global user.email "verified-email@example.com"
~~~

Use an email address verified on your GitHub account if you want GitHub to associate the commits with your profile.

Generate a local repository:

~~~bash
python customgraph.py --year 2025 --text "SANDIP" --commits 10 --build
~~~

This creates the customgraph-output folder as a separate Git repository. It does not rewrite or add commits to the CustomGraph source repository.

## Push to GitHub

1. Create a **new, empty** repository on GitHub. Do not initialize it with a README, license, or .gitignore.
2. Generate and push in one command:

~~~bash
python customgraph.py --year 2025 --text "SANDIP" --commits 10 --build --remote https://github.com/USERNAME/graph-art.git --push
~~~

Or add the remote and push after building:

~~~bash
git -C customgraph-output remote add origin https://github.com/USERNAME/graph-art.git
git -C customgraph-output push -u origin main
~~~

Use a repository you control. Never point --remote at the CustomGraph source repository or another repository containing work you want to keep.

## Options

| Option | Default | Description |
| --- | --- | --- |
| --text | HELLO | Text to draw. Supported: A–Z, 0–9, spaces and common punctuation. |
| --year | Required | Calendar year represented by the graph. |
| --commits | 10 | Commits for each lit pixel-day; allowed range is 1–50. |
| --out | customgraph-output | Local output directory. It must not already exist. |
| --build | Off | Create the dated-commit repository. Without it, CustomGraph only previews. |
| --remote | None | Remote URL for a new, empty repository. |
| --push | Off | Push main to the supplied remote. Requires --remote. |

CustomGraph limits a build to 10,000 commits. Each active pixel represents one calendar day; --commits controls the commit count and therefore the contribution intensity.

## How it works

1. Text is converted into a seven-row bitmap font.
2. The bitmap is centered in a 53-week contribution calendar.
3. Lit cells are mapped to dates in the selected year.
4. Preview mode displays the result without touching Git.
5. Build mode creates a new local Git repository and writes a dated commit sequence for each lit day using Git fast-import.

Commit timestamps are set to noon UTC. The selected Git author name and email are read from your local Git configuration.

## GitHub contribution requirements

These are synthetic, backdated commits made for contribution-graph artwork. They are not evidence of work performed on those dates.

GitHub may count commits only when its contribution rules are met. In particular, the commit author email must be verified on your GitHub account, and the commits must be pushed to a qualifying repository's default branch (or gh-pages). Contributions can take time to appear. Future dates will not appear until those dates arrive.

## Safety

- Preview is the default; no commits are created unless --build is supplied.
- The generated history is kept in a separate output directory.
- The output directory must not already exist; existing directories are never overwritten.
- --push is explicit and requires a remote URL.
- Do not use the CustomGraph source repository as the generated-artwork destination.

## Tests

Run the standard-library test suite:

~~~bash
python -m unittest discover -s tests -v
~~~

## License

MIT. See the LICENSE file.
