#!/usr/bin/env zsh
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT_DIR"

APP_HOST="${APP_HOST:-127.0.0.1}"
PORT="${PORT:-8000}"
VENV_DIR="${VENV_DIR:-.venv}"
PYCACHE_DIR="${PYCACHE_DIR:-/private/tmp/douyin_ops_agent_pycache}"
NO_INSTALL="${NO_INSTALL:-0}"
RELOAD="${RELOAD:-0}"
AUTO_PORT="${AUTO_PORT:-0}"

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required but was not found." >&2
  exit 1
fi

if [[ "$PORT" != <-> ]]; then
  echo "PORT must be a number, got: $PORT" >&2
  exit 1
fi

if command -v lsof >/dev/null 2>&1; then
  CANDIDATE_PORT="$PORT"
  ATTEMPTS=0
  while lsof -nP -iTCP:"$CANDIDATE_PORT" -sTCP:LISTEN >/dev/null 2>&1; do
    if [ "$AUTO_PORT" != "1" ]; then
      echo "Port $PORT is already in use. Try: PORT=8010 ./start.sh" >&2
      exit 1
    fi
    ATTEMPTS=$((ATTEMPTS + 1))
    if [ "$ATTEMPTS" -gt 20 ]; then
      echo "No free port found from $PORT to $CANDIDATE_PORT." >&2
      exit 1
    fi
    CANDIDATE_PORT=$((CANDIDATE_PORT + 1))
  done

  if [ "$CANDIDATE_PORT" != "$PORT" ]; then
    echo "Port $PORT is already in use. Using $CANDIDATE_PORT instead."
    PORT="$CANDIDATE_PORT"
  fi
fi

echo "Douyin Ops Agent MVP"
echo "Workspace: $ROOT_DIR"
echo "API: http://$APP_HOST:$PORT"

if [ ! -d "$VENV_DIR" ]; then
  echo "Creating virtual environment: $VENV_DIR"
  python3 -m venv "$VENV_DIR"
fi

source "$VENV_DIR/bin/activate"

if [ "$NO_INSTALL" != "1" ]; then
  echo "Installing API dependencies..."
  python -m pip install --upgrade pip
  python -m pip install -e '.[api]'
fi

echo "Running unit tests..."
python -m unittest discover -s tests/unit -p 'test_*.py'

echo "Starting API server..."
export PYTHONPYCACHEPREFIX="$PYCACHE_DIR"
if [ "$RELOAD" = "1" ]; then
  exec uvicorn services.api.main:app --host "$APP_HOST" --port "$PORT" --reload
fi

exec uvicorn services.api.main:app --host "$APP_HOST" --port "$PORT"
