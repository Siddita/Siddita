"""Build the panels and publish the profile README in one step.

GitHub serves README images from the "main" branch through a cache that can stay stale
for a long time, and it ignores ?v= query strings. Images addressed by commit are always
fresh, so this script commits the new images first, then points README.md at that commit.

Usage:  python publish.py "what changed"
"""
import re, subprocess, sys

REPO = "Siddita/Siddita"
EMAIL = "171249214+Siddita@users.noreply.github.com"
TRAILER = "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"


def git(*args):
    return subprocess.run(["git", "-c", f"user.email={EMAIL}", "-c", "user.name=Siddita Varma", *args],
                          check=True, capture_output=True, text=True).stdout.strip()


def main():
    msg = sys.argv[1] if len(sys.argv) > 1 else "Update profile panels"
    subprocess.run([sys.executable, "build_svgs.py"], check=True)
    git("add", "assets", "build_svgs.py", "publish.py")
    if git("diff", "--cached", "--name-only"):
        git("commit", "-q", "-m", msg + TRAILER)
    sha = git("rev-parse", "HEAD")
    with open("README.md", encoding="utf-8") as f:
        text = f.read()
    pinned = re.sub(r'(?:https://raw\.githubusercontent\.com/[\w-]+/[\w-]+/\w+/)?assets/([\w-]+\.svg)(?:\?v=\w+)?',
                    lambda m: f"https://raw.githubusercontent.com/{REPO}/{sha}/assets/{m.group(1)}", text)
    if pinned != text:
        with open("README.md", "w", encoding="utf-8") as f:
            f.write(pinned)
        git("add", "README.md")
        git("commit", "-q", "-m", f"Point README images at {sha[:7]}" + TRAILER)
    git("push", "-q")
    print("published; README images pinned to", sha[:7])


if __name__ == "__main__":
    main()
