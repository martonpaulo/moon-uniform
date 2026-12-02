#!/usr/bin/env bash
# Prepare a Claude Code cloud session for this repository with Skill Deck's engine (skill-deck#914).
# The packages and the Mac-only paths are in .github/cloud.json. After the engine, this repository
# installs its Python build chain into .venv, which the Makefile prefers, so `make validate` runs
# with no step by hand (#67, #52).
#
#   bash scripts/cloud-setup.sh            # set the session up (as root)
#   bash scripts/cloud-setup.sh --dry-run  # print each step's command and change nothing
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
parent="$(dirname "$root")"
deck="${SKILL_DECK:-$parent/workbench}"
if [[ -z "${SKILL_DECK:-}" && ! -d "$deck" ]]; then
  deck="$parent/skill-deck"
fi
engine="$deck/skills/bench-setup/scripts/cloud_setup.py"
if [[ ! -f "$engine" ]]; then
  echo "cloud-setup: no Skill Deck at $deck; attach martonpaulo/workbench to the session" >&2
  exit 2
fi
python3 "$engine" run --root "$root" "$@"

# The interpreter continuous integration uses (.github/actions/build-chain/action.yml), else the default one.
python="$(command -v python3.12 || command -v python3)"
venv="$root/.venv"
create=("$python" -m venv "$venv")
install=("$venv/bin/python" -m pip install --quiet --disable-pip-version-check -r "$root/requirements.txt")
# gftools builds fonts/ (make fonts) from an environment of its own, since its pins conflict with
# fontbakery's (#54).
gfvenv="$root/.venv-gftools"
gfcreate=("$python" -m venv "$gfvenv")
gfinstall=("$gfvenv/bin/python" -m pip install --quiet --disable-pip-version-check -r "$root/requirements-gftools.txt")
if [[ "${1:-}" == "--dry-run" ]]; then
  [[ -x "$venv/bin/python" ]] || echo "python: would run: ${create[*]}"
  echo "python: would run: ${install[*]}"
  [[ -x "$gfvenv/bin/python" ]] || echo "python: would run: ${gfcreate[*]}"
  echo "python: would run: ${gfinstall[*]}"
  exit 0
fi
# Idempotent: an existing environment is kept, and pip installs only what its file still lacks.
[[ -x "$venv/bin/python" ]] || "${create[@]}"
"${install[@]}"
echo "python: $("$venv/bin/python" --version) in .venv with requirements.txt"
[[ -x "$gfvenv/bin/python" ]] || "${gfcreate[@]}"
"${gfinstall[@]}"
echo "python: gftools in .venv-gftools with requirements-gftools.txt"
