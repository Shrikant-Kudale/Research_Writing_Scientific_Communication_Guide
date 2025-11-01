#!/usr/bin/env python3
"""Interactive backdated commit pipeline for Research-Writing-Scientific-Communication-Guide.

Creates one set of commits per study day (Day-01 .. Day-30, 2025-11-01 .. 2025-11-30)
with author/committer dates set to that day (+05:30), then optionally pushes to origin/main.
Run from the repository root:  python backdate_commit_pipeline.py
"""
import json
import os
import random
import subprocess
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TIMEOUT = 15  # seconds per git command
TZ = "+05:30"
START_DAY, END_DAY = 1, 30
REVISION_NOTES = [
    "clarified wording and examples.",
    "tightened the checklist and exercises.",
    "added a usage reminder for the helper script.",
    "proofread the guide and fixed small typos.",
    "improved the structure of the examples.",
    "re-read the day against the curriculum outline.",
]


def say(message=""):
    print(message, flush=True)


def git(*args, env=None, check=True):
    """Run a git command in ROOT with a timeout and return the CompletedProcess."""
    full_env = os.environ.copy()
    if env:
        full_env.update(env)
    result = subprocess.run(["git", *args], cwd=ROOT, env=full_env, capture_output=True,
                            text=True, timeout=TIMEOUT)
    if check and result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {result.stderr.strip() or result.stdout.strip()}")
    return result


def ask(prompt, default=None):
    """Prompt the user; return the default when the answer is empty."""
    suffix = f" [{default}]" if default is not None else ""
    answer = input(f"{prompt}{suffix}: ").strip()
    return answer if answer else default


def ask_int(prompt, default, low=1, high=20):
    """Prompt for an integer within bounds."""
    while True:
        raw = ask(prompt, str(default))
        try:
            value = int(raw)
            if low <= value <= high:
                return value
        except (TypeError, ValueError):
            pass
        say(f"  Please enter a whole number between {low} and {high}.")


def prepare_repo():
    """Clean stale locks, initialise the repo if needed and make sure identity is configured."""
    lock = ROOT / ".git" / "index.lock"
    if lock.exists():
        lock.unlink()
        say("Removed stale .git/index.lock")
    if not (ROOT / ".git").exists():
        say("No .git folder found - initialising repository...")
        git("init")
        if git("branch", "-M", "main", check=False).returncode != 0:
            git("symbolic-ref", "HEAD", "refs/heads/main")
        say("Repository initialised on branch 'main'.")
    for key, label in (("user.name", "Git user name"), ("user.email", "Git user email")):
        current = git("config", key, check=False).stdout.strip()
        if not current:
            value = ask(f"{label} is not configured. Enter {label.lower()}")
            while not value:
                value = ask(f"{label} cannot be empty. Enter {label.lower()}")
            git("config", key, value)
            say(f"  set {key} locally.")


def configure_remote():
    """Ask for the empty GitHub repository URL and register it as origin."""
    url = ask("Empty GitHub repository URL (leave blank to skip)", "")
    if not url:
        say("No remote configured; you can push later with: git push -u origin main")
        return None
    remotes = git("remote", check=False).stdout.split()
    if "origin" in remotes:
        git("remote", "set-url", "origin", url)
    else:
        git("remote", "add", "origin", url)
    say(f"Remote origin -> {url}")
    return url


def day_files(day):
    """Return repo-relative file paths of one day, README first."""
    folder = ROOT / f"Day-{day:02d}"
    names = sorted(p.name for p in folder.iterdir() if p.is_file())
    preferred = [n for n in ("README.md", "research_helper.py", "metadata.json") if n in names]
    others = [n for n in names if n not in preferred]
    return [f"Day-{day:02d}/{n}" for n in preferred + others]


def random_times(count, date_str):
    """Sorted distinct daytime timestamps (09:00-20:59) in ISO format with +05:30."""
    minutes = sorted(random.sample(range(9 * 60, 21 * 60), count))
    return [f"{date_str}T{m // 60:02d}:{m % 60:02d}:{random.randint(0, 59):02d}{TZ}" for m in minutes]


def commit_staged(message, stamp):
    """Commit the index with the given ISO timestamp; return False if nothing was staged."""
    if git("diff", "--cached", "--quiet", check=False).returncode == 0:
        return False
    env = {"GIT_AUTHOR_DATE": stamp, "GIT_COMMITTER_DATE": stamp}
    git("commit", "-m", message, env=env)
    return True


def append_revision_note(day, index, date_str):
    """Append a clean revision note to the day's README so the commit has a real change."""
    readme = ROOT / f"Day-{day:02d}" / "README.md"
    note = REVISION_NOTES[index % len(REVISION_NOTES)]
    with readme.open("a", encoding="utf-8") as handle:
        handle.write(f"\n> Revision note ({date_str}, pass {index + 1}): {note}\n")
    return f"Day-{day:02d}/README.md"


def process_day(day, min_commits, max_commits):
    """Create N commits for one day; return (planned, made, date)."""
    folder = ROOT / f"Day-{day:02d}"
    meta = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
    date_str = meta["date"]
    datetime.strptime(date_str, "%Y-%m-%d")  # raises ValueError on a malformed date
    messages = meta["commit_messages"]
    planned = random.randint(min_commits, max_commits)
    stamps = random_times(planned, date_str)
    files = day_files(day)
    if day == START_DAY:
        files = ["README.md", "repo_metadata.json", "backdate_commit_pipeline.py"] + files
    groups = min(planned, len(files))
    chunks = [files[i::groups] for i in range(groups)]
    made = 0
    for i in range(planned):
        if i < groups:
            git("add", "--", *chunks[i])
        else:
            git("add", "--", append_revision_note(day, i - groups, date_str))
        if commit_staged(messages[i % len(messages)], stamps[i]):
            made += 1
    return planned, made, date_str


def main():
    say("=== Backdated commit pipeline (Nov 2025 research-writing guide) ===")
    prepare_repo()
    configure_remote()
    min_commits = ask_int("Minimum commits per day", 2)
    max_commits = ask_int("Maximum commits per day", 5)
    if max_commits < min_commits:
        say("Maximum is below minimum; using the minimum for both.")
        max_commits = min_commits
    summary = []
    for day in range(START_DAY, END_DAY + 1):
        say(f"[Day-{day:02d}] working...")
        try:
            planned, made, date_str = process_day(day, min_commits, max_commits)
            summary.append((day, date_str, planned, made, "ok"))
            say(f"[Day-{day:02d}] {date_str}: {made}/{planned} commits created")
        except (RuntimeError, subprocess.TimeoutExpired, OSError, KeyError, ValueError) as error:
            summary.append((day, f"2025-11-{day:02d}", 0, 0, f"error: {error}"))
            say(f"[Day-{day:02d}] failed: {error}")
    say("\nDay    Date        Planned  Made  Status")
    say("-" * 50)
    for day, date_str, planned, made, status in summary:
        say(f"{day:02d}     {date_str}  {planned:7d}  {made:4d}  {status}")
    say(f"\nTotal commits: {sum(row[3] for row in summary)}")
    answer = input("Push all commits to origin main now? [y/N]: ").strip().lower()
    if answer == "y":
        try:
            result = subprocess.run(["git", "push", "-u", "origin", "main"], cwd=ROOT, text=True, timeout=120)
            say("Push finished." if result.returncode == 0 else "Push failed - check the remote URL and credentials.")
        except subprocess.TimeoutExpired:
            say("Push timed out; try running 'git push -u origin main' manually.")
    else:
        say("Skipped push. Run 'git push -u origin main' when ready.")


if __name__ == "__main__":
    main()
