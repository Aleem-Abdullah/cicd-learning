"""Build step: turns our app into a small static website in the `site/` folder.

In a real project this would be "compile the code" or "build a Docker image".
The CD part of the pipeline deploys whatever this step produces.
"""

import datetime
import os
import pathlib

from app.calculator import add, divide, multiply, subtract

OUT_DIR = pathlib.Path("site")


def main():
    OUT_DIR.mkdir(exist_ok=True)
    sha = os.environ.get("GITHUB_SHA")
    commit = sha[:7] if sha else "local-build"
    built_at = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    rows = "\n".join(
        f"<tr><td>{expr}</td><td>{result}</td></tr>"
        for expr, result in [
            ("2 + 3", add(2, 3)),
            ("10 - 4", subtract(10, 4)),
            ("6 x 7", multiply(6, 7)),
            ("9 / 3", divide(9, 3)),
        ]
    )
    html = f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><title>My first CI/CD deploy</title></head>
<body style="font-family: sans-serif; max-width: 600px; margin: 40px auto;">
  <h1>Deployed by my CI/CD pipeline</h1>
  <p>Commit: <code>{commit}</code> &middot; Built: {built_at}</p>
  <table border="1" cellpadding="6">{rows}</table>
</body>
</html>
"""
    (OUT_DIR / "index.html").write_text(html, encoding="utf-8")
    print(f"Built {OUT_DIR / 'index.html'} (commit {commit})")


if __name__ == "__main__":
    main()
