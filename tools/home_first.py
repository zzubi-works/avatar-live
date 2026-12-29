"""The new homepages before the new guide: the public site as it is, with only its four homepages exchanged.

    python tools/home_first.py [ref of the public site, origin/main]      -> .local/home-first/docs

Run build.py first; the homepages come from docs/. The public guide has a site.css and a site.js of its own under the same names, so everything the
homepages use stands in a folder of its own, assets/home5/. The new guide, its pictures, its search and its old-address pages stay out: the script stops
when any file of the public site would change except the four homepages, or when a homepage points at something that is not there.
"""
import io
import os
import re
import shutil
import subprocess
import sys
import tarfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, ".local", "home-first")
HOMES = ["docs/%s/index.html" % k for k in ("ko", "en", "ja", "zh")]
FOLDER = "home5"
NOT_HOME = ("guide", "docs.css", "docs.js")  # assets of the guide's pages


def files(folder):
    found = {}
    for at, _, names in os.walk(folder):
        for n in names:
            path = os.path.join(at, n)
            with open(path, "rb") as f:
                found[os.path.relpath(path, folder).replace("\\", "/")] = f.read()
    return found


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ref = sys.argv[1] if len(sys.argv) > 1 else "origin/main"
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    with tarfile.open(fileobj=io.BytesIO(subprocess.run(["git", "-c", "core.autocrlf=false", "archive", ref, "docs"], cwd=ROOT, check=True, capture_output=True).stdout)) as t:
        t.extractall(OUT, filter="data")
    public = files(OUT)
    built = os.path.join(ROOT, "docs")
    shutil.copytree(os.path.join(built, "assets"), os.path.join(OUT, "docs", "assets", FOLDER), ignore=lambda at, names: [n for n in names if at == os.path.join(built, "assets") and n in NOT_HOME])
    for home in HOMES:
        with open(os.path.join(ROOT, home), encoding="utf-8") as f:
            text = f.read()
        with open(os.path.join(OUT, home), "w", encoding="utf-8", newline="\n") as f:
            f.write(re.sub(r"(\.\./|/avatar-live/)assets/", r"\1assets/%s/" % FOLDER, text))
    now = files(OUT)
    changed, gone = sorted(p for p in public if p in now and now[p] != public[p]), sorted(p for p in public if p not in now)
    added = sorted(p for p in now if p not in public)
    wrong = ["changed: " + p for p in changed if p not in HOMES] + ["gone: " + p for p in gone] + ["added: " + p for p in added if not p.startswith("docs/assets/%s/" % FOLDER) or p.endswith((".html", ".json"))]
    for home in HOMES:
        text = now[home].decode("utf-8")
        links = re.findall(r'(?:href|src|poster)="([^"]+)"', text) + [x.split()[0] for s in re.findall(r'srcset="([^"]+)"', text) for x in s.split(",")]
        ids = set(re.findall(r'\bid="([^"]+)"', text))
        for link in sorted(set(links)):
            link = link.replace("https://zzubi-works.github.io/avatar-live/", "../")
            if re.match(r"[a-z]+:|//", link):
                continue
            path, _, mark = link.partition("#")
            path = path.partition("?")[0]
            to = os.path.normpath(os.path.join(os.path.dirname(home), path)).replace("\\", "/") if path else home
            if to == "docs" or path.endswith("/"):
                to = to + "/index.html"
            if to not in now or (to == home and mark and mark not in ids):
                wrong.append("%s points at %s" % (home, link))
    with open(os.path.join(OUT, "files.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("changed\n%s\n\nadded\n%s\n" % ("\n".join(changed), "\n".join(added)))
    print("public site %s: %d files. changed %d, gone %d, added %d (%.1f MB). The list: .local/home-first/files.txt" % (
        ref, len(public), len(changed), len(gone), len(added), sum(len(now[p]) for p in added) / 1e6))
    print("\n".join(changed))
    if wrong:
        sys.exit("NOT READY\n" + "\n".join(wrong))
    print("the guide and every other page are the public ones, byte for byte")


if __name__ == "__main__":
    main()
