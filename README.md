# CustomGraph

**Turn text into pixel art for a GitHub contribution calendar.**

CustomGraph is a Python command-line tool that converts text into a seven-row bitmap, maps its active pixels to calendar dates, and can build a separate Git repository containing dated commits for the artwork.

It runs locally with Python and Git. There is no website, backend, database, or third-party Python dependency.

## Preview

![CustomGraph preview spelling SANDIPGG](assets/customgraph-preview.svg)

The image above is a visual sample of the seven-row pattern generated from `SANDIPGG`.

Try the preview locally:

```bash
python customgraph.py --year 2026 --text "SANDIPGG"
```

Preview mode only prints the pattern and mapped dates. It does not create commits or modify a repository.

## Requirements

- Python 3.10 or newer
- Git installed and available on your PATH
- A GitHub account if you want to publish the generated artwork

No Python packages need to be installed.

## Quick start

### 1. Configure your Git identity

Use the name and an email address verified on your GitHub account:

```bash
git config --global user.name "Your Name"
git config --global user.email "verified-email@example.com"
```

### 2. Preview your text

```bash
python customgraph.py --year 2026 --text "SANDIPGG"
```

### 3. Build a separate artwork repository

```bash
python customgraph.py --year 2026 --text "SANDIPGG" --commits 10 --build
```

This creates `customgraph-output/` as a separate local Git repository. It does not add generated commits to the CustomGraph source repository.

### 4. Publish the artwork

Create a **new, empty** repository on GitHub. Do not initialize it with a README, license, or `.gitignore`.

Then run:

```bash
python customgraph.py --year 2026 --text "SANDIPGG" --commits 10 --build --remote https://github.com/USERNAME/graph-art.git --push
```

Alternatively, if you have already built the output repository:

```bash
git -C customgraph-output remote add origin https://github.com/USERNAME/graph-art.git
git -C customgraph-output push -u origin main
```

Only push to a repository you control. Never use the CustomGraph source repository as the destination.

## Command options

| Option | Default | Description |
| --- | --- | --- |
| `--text` | `HELLO` | Text to draw. Supports A–Z, 0–9, spaces and common punctuation. |
| `--year` | Required | Calendar year represented by the artwork. |
| `--commits` | `10` | Commits per active pixel-day; valid range is 1–50. |
| `--out` | `customgraph-output` | Output directory. It must not already exist. |
| `--build` | Off | Build the separate dated-commit repository. |
| `--remote` | None | Remote URL for a new, empty repository. |
| `--push` | Off | Push the generated `main` branch; requires `--remote`. |

A build is limited to 10,000 commits. Each visible active pixel represents one calendar date. The `--commits` option controls how many commits are generated for each active date.

## How it works

1. Text is converted into a seven-row bitmap using the built-in font.
2. The bitmap is positioned in a 53-column contribution-calendar layout.
3. Active cells are mapped to dates in the selected calendar year.
4. Preview mode displays the pattern and its dates without touching Git.
5. Build mode creates a separate local repository and writes a dated commit sequence using Git fast-import.

Commit timestamps are set to noon UTC. The author name and email come from your local Git configuration.

## Important: generated contribution history

CustomGraph creates **synthetic, backdated commits for contribution-graph artwork**. They are not evidence of work performed on those dates.

GitHub decides which commits appear on a contribution graph. Its contribution requirements apply, including verified author email and a qualifying repository/branch. Contributions may take time to appear, and future dates will not appear until those dates arrive.

## Safety

- Preview is the default; commits are created only when `--build` is supplied.
- Generated history is kept in a separate output directory.
- Existing output directories are never overwritten.
- Pushing is explicit and requires a remote URL.
- Do not point the remote at the CustomGraph source repository.

## Support and feedback

If something does not work as expected, or you have an idea for an improvement, you can:

- **[Open a GitHub issue](https://github.com/Sandipeyy/CustomGraph/issues/new/choose)** for bugs, questions, and feature requests. Include the command you ran, what you expected, what happened, and your Python/Git versions. Remove any personal information or access tokens before sharing logs.
- **[Send me a DM on Discord](https://discord.com/users/716445719807918160)** if you'd rather contact the maintainer directly.

For bugs, GitHub Issues are the best place to report them because the details stay with the project and can be tracked.

## Run the tests

The test suite uses Python's standard library:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions also runs the test suite on pushes and pull requests.

## License

MIT. See [LICENSE](LICENSE).
