"""Read-only Git preflight for an explicitly selected repository and remote."""
import os
import subprocess
from pathlib import Path


def check_repository(path, expected_remote, timeout=20):
    repo = Path(path).resolve(strict=True)
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")

    def git(*args):
        result = subprocess.run(["git", "-c", "safe.directory=" + str(repo), "-C", str(repo), *args], capture_output=True, text=True, env=env, timeout=timeout, check=False)
        if result.returncode:
            raise RuntimeError("Git command or remote check failed")
        return result.stdout.strip()

    if git("status", "--porcelain", "--untracked-files=all"):
        raise RuntimeError("Repository has uncommitted changes")
    branch = git("branch", "--show-current")
    if not branch:
        raise RuntimeError("Detached HEAD")
    remote = git("remote", "get-url", "origin")
    if remote != expected_remote:
        raise RuntimeError("Unexpected remote")
    head = git("rev-parse", "HEAD")
    lines = git("ls-remote", "--exit-code", "--heads", "origin", "refs/heads/" + branch).splitlines()
    if len(lines) != 1 or lines[0].split()[0] != head:
        raise RuntimeError("Remote branch does not match local HEAD")
    return {"branch": branch, "head": head, "clean": True, "remote_matches": True}
