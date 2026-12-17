#!/usr/bin/env python3
"""Chunked variant of github_push_site.py: same safety rules, but builds the
tree incrementally (base_tree chaining in chunks) so very large change sets
do not time out GitHub's single tree POST. Also skips blob uploads for blobs
that already exist on the server (checked via GET /git/blobs/<sha>, where the
sha is the local git blob id from `git rev-parse HEAD:path`).
"""
import base64
import json
import subprocess
import sys
import urllib.error
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

API = "https://api.github.com"
REPO = "kiyotomokurodaut-source/A"
REPO_DIR = "/home/hatch/workspace/kurodaschool-site/repo-A"
PARENT = 'fd8fec9223a0e70ce091a93172360653c5846e90'
REMOTE_PARENT = 'fd8fec9223a0e70ce091a93172360653c5846e90'
LOCAL_HEAD = 'ab42ec945d4967b8197f0abe92867ec2e1533179'
CHUNK = 120


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


opener = urllib.request.build_opener(NoRedirect())


def api(method, path, payload=None, allow_404=False):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(API + path, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github", allowed_hosts=["api.github.com"])
    try:
        with opener.open(req, timeout=120) as resp:
            return read_json_response(resp)
    except urllib.error.HTTPError as e:
        if allow_404 and e.code == 404:
            return None
        body = e.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(f"{method} {path} -> HTTP {e.code}: {body}") from None


def git(*args):
    return subprocess.run(
        ["git", "-C", REPO_DIR, *args], capture_output=True, check=True
    ).stdout


def main():
    info = api("GET", f"/repos/{REPO}")
    print(f"repo ok: {info['full_name']} default_branch={info['default_branch']}", flush=True)

    ref = api("GET", f"/repos/{REPO}/git/ref/heads/main")
    remote_head = ref["object"]["sha"]
    print(f"remote main: {remote_head}", flush=True)
    if not remote_head.startswith(REMOTE_PARENT):
        raise RuntimeError(
            f"remote main moved ({remote_head}); aborting instead of rewriting history"
        )
    remote_commit = api("GET", f"/repos/{REPO}/git/commits/{remote_head}")
    base_tree = remote_commit["tree"]["sha"]

    out = git("-c", "diff.renames=false", "diff", "--name-status",
              f"{PARENT}..{LOCAL_HEAD}").decode()
    changes = []
    deletions = []
    for line in out.strip().splitlines():
        status, path = line.split("\t", 1)
        if status in ("A", "M"):
            changes.append(path)
        elif status == "D":
            deletions.append(path)
        else:
            raise RuntimeError(f"unexpected change type {status} for {path}; aborting")
    print(f"{len(changes)} files to upload, {len(deletions)} to delete", flush=True)

    tree_items = []
    uploaded = skipped = 0
    for i, path in enumerate(changes):
        blob_sha = git("rev-parse", f"{LOCAL_HEAD}:{path}").decode().strip()
        existing = api("GET", f"/repos/{REPO}/git/blobs/{blob_sha}", allow_404=True)
        if existing is None:
            content = git("show", f"{LOCAL_HEAD}:{path}")
            blob = api(
                "POST",
                f"/repos/{REPO}/git/blobs",
                {"content": base64.b64encode(content).decode(), "encoding": "base64"},
            )
            blob_sha = blob["sha"]
            uploaded += 1
        else:
            skipped += 1
        tree_items.append(
            {"path": path, "mode": "100644", "type": "blob", "sha": blob_sha}
        )
        if (i + 1) % 100 == 0:
            print(f"blobs {i + 1}/{len(changes)} (uploaded {uploaded}, existing {skipped})", flush=True)
    print(f"blobs ready: uploaded {uploaded}, already existed {skipped}", flush=True)

    for path in deletions:
        tree_items.append({"path": path, "mode": "100644", "type": "blob", "sha": None})

    tree_sha = base_tree
    for start in range(0, len(tree_items), CHUNK):
        part = tree_items[start:start + CHUNK]
        tree = api(
            "POST", f"/repos/{REPO}/git/trees", {"base_tree": tree_sha, "tree": part}
        )
        tree_sha = tree["sha"]
        print(f"tree chunk {start // CHUNK + 1}: {len(part)} entries -> {tree_sha}", flush=True)

    message = git("log", "-1", "--format=%B", LOCAL_HEAD).decode().strip()
    commit = api(
        "POST",
        f"/repos/{REPO}/git/commits",
        {"message": message, "tree": tree_sha, "parents": [remote_head]},
    )
    print(f"new commit: {commit['sha']}", flush=True)

    api(
        "PATCH",
        f"/repos/{REPO}/git/refs/heads/main",
        {"sha": commit["sha"], "force": False},
    )
    ref2 = api("GET", f"/repos/{REPO}/git/ref/heads/main")
    assert ref2["object"]["sha"] == commit["sha"], "ref did not move to the new commit"
    print(f"main now at {ref2['object']['sha']}", flush=True)


if __name__ == "__main__":
    main()
