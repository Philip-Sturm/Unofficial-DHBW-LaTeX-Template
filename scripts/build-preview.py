#!/usr/bin/env python3
"""Build a neutral preview from tracked HEAD files, never local user data."""
import argparse
import pathlib
import shutil
import subprocess
import tempfile
import zipfile

def run(*args, cwd=None):
    subprocess.run(args, cwd=cwd, check=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=pathlib.Path, default=None,
                        help="Output PDF (default: sibling of repository)")
    args = parser.parse_args()
    root = pathlib.Path(__file__).resolve().parents[1]
    output = (args.output or root.parent / "DHBW_Vorlage_Vorschau.pdf").resolve()
    for executable in ("git", "pdflatex", "biber"):
        if not shutil.which(executable):
            raise SystemExit(f"Required executable missing: {executable}")
    with tempfile.TemporaryDirectory(prefix="dhbw-preview-") as tmp:
        work = pathlib.Path(tmp)
        archive = work / "source.zip"
        run("git", "archive", "--format=zip", "-o", str(archive), "HEAD", cwd=root)
        with zipfile.ZipFile(archive) as source:
            forbidden = {"metadata.local.tex", "img/company-logo.png",
                         "img/university-logo.png", "img/ABB_Logo.png", "img/logo.jpg"}
            if forbidden.intersection(source.namelist()):
                raise SystemExit("Preview aborted: personal metadata or logos are tracked.")
            source.extractall(work)
        build = work / "build"
        build.mkdir(exist_ok=True)
        tex = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
               "-file-line-error", "-output-directory=build", "master.tex"]
        version = subprocess.check_output(["pdflatex", "--version"], text=True)
        if "MiKTeX" in version:
            tex.insert(1, "--disable-installer")
        run(*tex, cwd=work)
        run("biber", "--output-directory=build", "master", cwd=work)
        run(*tex, cwd=work)
        run(*tex, cwd=work)
        output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(build / "master.pdf", output)
    print(f"Preview: {output}")

if __name__ == "__main__":
    main()
