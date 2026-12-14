#!/usr/bin/env python3
"""Commits carry only the project's contact address or a no-reply address (#112).

AGENTS.md makes the contact address the only one the repository may carry. Commits made before
BASELINE carry the account's personal address; the owner kept that history, and `.mailmap` shows
the contact address for them. This checks two things:

- every commit after BASELINE has an allowed author and committer address, read raw, without the
  mailmap, so `.mailmap` cannot hide a new commit made with the personal address;
- every commit in the history shows an allowed address through `.mailmap`, so `git log` and
  `git shortlog` show no other one.

In a shallow clone (CI checks out one commit), BASELINE may be missing: the commits that are
present are then checked raw, which covers the pushed commit.

Usage: commit_addresses.py [--root DIR]   -> exit 1 on a commit with another address
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'sources'))

import metadata as md   # noqa: E402

# The last commit on main before this check: older commits are covered by .mailmap only.
BASELINE = '423ac880d1a282dcc45c69cc7dbec60bdba8a093'

NOREPLY = ('noreply@github.com', 'noreply@anthropic.com')
NOREPLY_DOMAIN = '@users.noreply.github.com'
# A bot that committed before BASELINE with its service's own address, not a person's.
LEGACY_NAMES = ('ImgBotApp',)
# Commits on main after BASELINE that carry another address and cannot be rewritten, as main is never
# rebased: each is listed by full SHA, so a new commit is never exempt, and .mailmap still has to map it (#124).
PUSHED = {
    '7bd877b5335fa9d047921bee1202403feee397dd',   # a Dependabot pull request merged on github.com
}


def allowed(address, name=None):
    return (address == md.EMAIL or address in NOREPLY or address.endswith(NOREPLY_DOMAIN)
            or name in LEGACY_NAMES)


def git(root, *args):
    return subprocess.run(['git', '-C', root, *args], capture_output=True, text=True, check=True).stdout


def has_commit(root, sha):
    return subprocess.run(['git', '-C', root, 'cat-file', '-e', sha + '^{commit}'],
                          capture_output=True).returncode == 0


def problems(root, baseline=BASELINE, pushed=PUSHED):
    found = []
    span = f'{baseline}..HEAD' if has_commit(root, baseline) else 'HEAD'
    for line in git(root, 'log', '--format=%H %ae %ce', span).splitlines():
        sha, author, committer = line.split(' ')
        if sha in pushed:
            continue
        for role, address in (('author', author), ('committer', committer)):
            if not allowed(address):
                found.append(f'{sha[:7]}: {role} address is not the contact address or a no-reply one')
    for line in git(root, 'log', '--format=%h%x09%aE%x09%aN%x09%cE%x09%cN').splitlines():
        sha, author, author_name, committer, committer_name = line.split('\t')
        for role, address, name in (('author', author, author_name),
                                    ('committer', committer, committer_name)):
            if not allowed(address, name):
                found.append(f'{sha}: {role} address shown through .mailmap is not an allowed one')
    return found


def self_test():
    """A new commit with another address fails even when .mailmap maps that address."""
    with tempfile.TemporaryDirectory() as root:
        def commit(address, message):
            env = dict(os.environ, GIT_AUTHOR_NAME='Test', GIT_AUTHOR_EMAIL=address,
                       GIT_COMMITTER_NAME='Test', GIT_COMMITTER_EMAIL=address)
            subprocess.run(['git', '-C', root, '-c', 'commit.gpgsign=false', 'commit', '-q', '--allow-empty', '-m', message],
                           env=env, check=True)
        subprocess.run(['git', 'init', '-q', root], check=True)
        commit('old@example.com', 'old')
        with open(os.path.join(root, '.mailmap'), 'w') as handle:
            handle.write(f'<{md.EMAIL}> <old@example.com>\n')
        baseline = git(root, 'rev-parse', 'HEAD').strip()
        assert problems(root, baseline) == [], 'a mapped commit before the baseline must pass'
        commit(md.EMAIL, 'contact')
        assert problems(root, baseline) == [], 'a commit with the contact address must pass'
        commit('old@example.com', 'new')
        assert len(problems(root, baseline)) == 2, 'a new commit with a mapped address must fail'
        assert len(problems(root, 'f' * 40)) == 4, 'without the baseline every commit is read raw'
        new = git(root, 'rev-parse', 'HEAD').strip()
        assert problems(root, baseline, {new}) == [], 'a listed pushed commit is exempt from the raw read'
        commit('old@example.com', 'newer')
        assert len(problems(root, baseline, {new})) == 2, 'the list never exempts another commit'


def main(argv):
    root = argv[argv.index('--root') + 1] if '--root' in argv else ROOT
    self_test()
    found = problems(root)
    for item in found:
        print(item)
    if found:
        print('commit addresses: fix the author with git commit --amend --reset-author before pushing')
        return 1
    print('commit addresses: ok')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
