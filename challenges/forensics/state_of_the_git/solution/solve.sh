#!/bin/sh
# Extract, then look at every branch, not only main.
set -e
d=$(mktemp -d); tar xzf "$(dirname "$0")/../state_of_the_git.tar.gz" -C "$d"; cd "$d/infra"
git branch -a                 # main and hotfix-creds
git log --all --oneline | wc -l
git log --all -p | grep -o 'TUCTF{[^}]*}' | head -1
