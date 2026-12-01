#!/usr/bin/env python3
"""Organizer script: builds state_of_the_git.tar.gz (a repo with many commits;
one commit on a side branch contains the flag). Needs git installed."""
import os, shutil, subprocess, tempfile
here = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp()
repo = os.path.join(tmp, "infra")
os.makedirs(repo)
env = dict(os.environ, GIT_AUTHOR_NAME="ops", GIT_AUTHOR_EMAIL="ops@example.invalid",
           GIT_COMMITTER_NAME="ops", GIT_COMMITTER_EMAIL="ops@example.invalid",
           GIT_AUTHOR_DATE="2023-01-01T00:00:00", GIT_COMMITTER_DATE="2023-01-01T00:00:00")
def git(*a):
    subprocess.run(["git", *a], cwd=repo, env=env, check=True, capture_output=True)
git("init", "-b", "main")
def commit(msg, name, text):
    open(os.path.join(repo, name), "w").write(text)
    git("add", "-A"); git("commit", "-m", msg)
for i in range(1, 21):
    commit("update deploy config %d" % i, "deploy.yaml", "replicas: %d\nregion: eu-1\n" % (i % 5 + 1))
git("checkout", "-b", "hotfix-creds")
commit("temp: add service token", "token.env", "SERVICE_TOKEN=TUCTF{g1t_r3m3mb3rs_3v3ryth1ng}\n")
os.remove(os.path.join(repo, "token.env"))
git("add", "-A"); git("commit", "-m", "remove token")
git("checkout", "main")
for i in range(21, 26):
    commit("release %d" % i, "deploy.yaml", "replicas: %d\nregion: eu-1\n" % (i % 5 + 1))
subprocess.run(["tar", "czf", os.path.join(here, "state_of_the_git.tar.gz"), "-C", tmp, "infra"], check=True)
shutil.rmtree(tmp)
