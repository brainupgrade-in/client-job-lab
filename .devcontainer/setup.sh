#!/usr/bin/env bash
# Runs once when the codespace (or its prebuild) is created.
# Installs every tool the labs use, so participants spend no time on setup.
set -euo pipefail
cd "$(dirname "$0")/.."

retry() {
  for n in 1 2 3; do
    "$@" && return 0
    echo "   attempt $n failed, retrying in 10 seconds..."
    sleep 10
  done
  return 1
}
export UV_HTTP_TIMEOUT=120

echo "== 1/2 uv and the Python packages"
retry bash -c 'curl -LsSf https://astral.sh/uv/install.sh | sudo env UV_INSTALL_DIR=/usr/local/bin INSTALLER_NO_MODIFY_PATH=1 sh'
if curl -s -o /dev/null -m 15 https://pypi.org/simple/pip/; then
  retry uv sync --all-groups
else
  # Some codespace regions (seen in India, Dec 2026) cannot reach PyPI's servers.
  echo "   PyPI is not reachable from here. Using the Aliyun PyPI mirror instead."
  retry uv sync --all-groups --default-index https://mirrors.aliyun.com/pypi/simple/
  git checkout -- uv.lock
fi

echo "== 2/2 OpenCode (the coding agent)"
retry bash -c 'curl -fsSL https://opencode.ai/install | bash'
sudo ln -sf "$HOME/.opencode/bin/opencode" /usr/local/bin/opencode

uv --version && opencode --version && uv run pytest -q
echo "== Setup done"
