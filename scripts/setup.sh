#!/usr/bin/env bash
#
# mutate - dependency check and project setup.
#
#   bash scripts/setup.sh            check only, changes NOTHING (the default)
#   bash scripts/setup.sh install    create .venv and install requirements.txt
#
# This script never uses sudo and never installs a system package. System
# packages are the machine's job (workstation-setup's ansible/vars.yml); this
# script only reports which ones are missing and prints the command to run.
# See TRACKING.md section 8 update 34 for why declaration lives with the
# project even when installation is global.
#
# It never touches ridge/data/ and never runs ridge.fetch_restricted. Those
# tables carry negative redistribution licences and fetching them is the
# user's explicit decision, not a setup step.

set -uo pipefail
# Deliberately NOT set -e: check mode reports every problem it finds rather
# than stopping at the first one.

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MODE="${1:-check}"

if [[ "$MODE" != "check" && "$MODE" != "install" ]]; then
    echo "usage: bash scripts/setup.sh [check|install]" >&2
    exit 2
fi

PROBLEMS=0
if [[ -t 1 ]]; then
    R=$'\e[31m'; G=$'\e[32m'; Y=$'\e[33m'; B=$'\e[1m'; N=$'\e[0m'
else
    R=''; G=''; Y=''; B=''; N=''
fi

ok()   { printf '  %sok%s    %s\n' "$G" "$N" "$1"; }
bad()  { printf '  %sMISS%s  %s\n' "$R" "$N" "$1"; PROBLEMS=$((PROBLEMS + 1)); }
note() { printf '  %s~%s     %s\n' "$Y" "$N" "$1"; }
head_() { printf '\n%s%s%s\n' "$B" "$1" "$N"; }

# The system python3, guaranteed to be outside any active virtual environment.
# getconf PATH yields /bin:/usr/bin only, so neither .venv nor ~/.local/bin can
# shadow it, and VIRTUAL_ENV is dropped so python3 cannot re-enter a venv.
sys_python() { env -u VIRTUAL_ENV PATH="$(getconf PATH)" python3 "$@"; }

# ---------------------------------------------------------------------------
head_ "The standard-library invariant"
# This is the check that matters most. The bitrate/ analyses are deliberately
# standard-library only so that every number in them can be reproduced on a
# bare Python install by someone who does not trust this repository. The venv
# below is strictly ADDITIVE and must never become the way the tests are run.

if ! sys_python -c '' 2>/dev/null; then
    bad "no system python3 on $(getconf PATH)"
else
    ok "system python3 is $(sys_python --version 2>&1 | awk '{print $2}')"
    if (cd "$REPO" && PYTHONPATH=. sys_python -m unittest discover -s bitrate -t . -q) \
            >/tmp/mutate-setup-tests.$$ 2>&1; then
        ran=$(grep -oE '^Ran [0-9]+ tests' /tmp/mutate-setup-tests.$$ | awk '{print $2}')
        ok "bitrate suite passes on bare python3 with no venv (${ran:-?} tests)"
    else
        bad "bitrate suite FAILS on bare python3 - the reproducibility claim is broken"
        tail -15 /tmp/mutate-setup-tests.$$ | sed 's/^/        /'
    fi
    rm -f /tmp/mutate-setup-tests.$$
fi

# ---------------------------------------------------------------------------
head_ "System packages (installed by the machine, not by this script)"
missing_apt=()
check_bin() {
    if command -v "$1" >/dev/null 2>&1; then
        ok "$1 ($2)"
    else
        bad "$1 - from $2"
        missing_apt+=("$2")
    fi
}
check_bin pdftotext poppler-utils
check_bin pdfinfo    poppler-utils
check_bin pdftoppm   poppler-utils
check_bin tesseract  tesseract-ocr

if ((${#missing_apt[@]})); then
    uniq_apt=$(printf '%s\n' "${missing_apt[@]}" | sort -u | tr '\n' ' ')
    printf '\n        This script will not install these. Either let workstation-setup\n'
    printf '        provide them, or run:  sudo apt install %s\n' "$uniq_apt"
fi

# ---------------------------------------------------------------------------
head_ "Developer tooling (machine-global uv tools, not project dependencies)"
if ! command -v uv >/dev/null 2>&1; then
    bad "uv - needed for the venv below; see https://docs.astral.sh/uv/"
else
    ok "uv $(uv --version 2>&1 | awk '{print $2}')"
    tools=$(uv tool list 2>/dev/null)
    check_tool() {
        local name="$1" want="$2" line
        line=$(printf '%s\n' "$tools" | grep -E "^${name} v" | head -1)
        if [[ -z "$line" ]]; then
            bad "$name - uv tool install ${name}==${want}"
        else
            local have="${line##*v}"
            if [[ "$have" == "$want" ]]; then
                ok "$name $have"
            else
                note "$name $have (pinned elsewhere at $want; not changing it)"
            fi
        fi
    }
    # pylint gates every commit in this repository and is held at 10.00/10.
    check_tool pylint          4.2.0
    check_tool git-filter-repo 2.47.0
fi

# ---------------------------------------------------------------------------
head_ "Project virtual environment (.venv, additive only)"
VENV="$REPO/.venv"
VPY="$VENV/bin/python"

if [[ "$MODE" == "install" ]]; then
    if ! command -v uv >/dev/null 2>&1; then
        bad "cannot create .venv without uv"
    else
        echo "  creating $VENV"
        if uv venv "$VENV"; then
            echo "  installing from requirements.txt"
            if uv pip install --python "$VPY" -r "$REPO/requirements.txt"; then
                ok "venv installed"
            else
                bad "uv pip install failed"
            fi
        else
            bad "uv venv failed"
        fi
    fi
fi

if [[ ! -x "$VPY" ]]; then
    if [[ "$MODE" == "check" ]]; then
        bad ".venv absent - run: bash scripts/setup.sh install"
    fi
else
    ok ".venv exists ($("$VPY" --version 2>&1 | awk '{print $2}'))"
    if command -v uv >/dev/null 2>&1; then
        dry=$(uv pip install --python "$VPY" --dry-run -r "$REPO/requirements.txt" 2>&1)
        if [[ $? -ne 0 ]]; then
            note "could not verify .venv against requirements.txt (offline?)"
        elif printf '%s' "$dry" | grep -qiE '^ *\+ |would (install|download)'; then
            bad ".venv does not match requirements.txt - run: bash scripts/setup.sh install"
            printf '%s\n' "$dry" | grep -iE '^ *\+ ' | head -10 | sed 's/^/        /'
        else
            ok ".venv matches requirements.txt"
        fi
    fi
    # The two ribosome scripts are the only things that need the venv. They
    # import gemmi and scipy WITHOUT a guard, so an absent venv makes them
    # unimportable rather than degraded. See TRACKING.md update 34.
    for mod in gemmi scipy; do
        if "$VPY" -c "import $mod" 2>/dev/null; then
            ok "$mod importable in .venv"
        else
            bad "$mod missing from .venv (bitrate/ribosome_tools/contacts.py needs it)"
        fi
    done
fi

# ---------------------------------------------------------------------------
head_ "Zero-dependency fallback"
# pdftext.py must stay in the repository permanently. It has no dependencies at
# all, so it is the extractor that still works on a machine where none of the
# above has been set up, and it is what actually read Drake 1991.
if [[ -f "$REPO/bitrate/proteomics_tools/pdftext.py" ]]; then
    if sys_python "$REPO/bitrate/proteomics_tools/pdftext.py" --help >/dev/null 2>&1 \
       || sys_python -c "import ast,sys; ast.parse(open(sys.argv[1]).read())" \
            "$REPO/bitrate/proteomics_tools/pdftext.py" >/dev/null 2>&1; then
        ok "bitrate/proteomics_tools/pdftext.py present and parses on bare python3"
    else
        bad "pdftext.py present but does not parse"
    fi
else
    bad "bitrate/proteomics_tools/pdftext.py is MISSING - the no-dependency fallback"
fi

# ---------------------------------------------------------------------------
head_ "Restricted data"
# Asserted, not acted on. This script must never fetch these.
if [[ -d "$REPO/ridge/data" ]]; then
    ok "ridge/data/ left untouched (setup never runs ridge.fetch_restricted)"
fi

# ---------------------------------------------------------------------------
if ((PROBLEMS == 0)); then
    printf '\n%sAll checks passed.%s\n' "$G" "$N"
    exit 0
fi
printf '\n%s%d check(s) failed.%s' "$R" "$PROBLEMS" "$N"
if [[ "$MODE" == "check" ]]; then
    printf ' Nothing was changed. Re-run with "install" to create the venv.\n'
else
    printf '\n'
fi
exit 1
