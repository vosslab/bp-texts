#!/usr/bin/env bash
# Local preview for the GitHub Pages build.

set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

server_pid=""
opener_pid=""

cleanup() {
	local status=$?
	trap - EXIT INT TERM HUP
	if [ -n "${opener_pid}" ] && kill -0 "${opener_pid}" 2>/dev/null; then
		kill "${opener_pid}" 2>/dev/null || true
	fi
	if [ -n "${server_pid}" ] && kill -0 "${server_pid}" 2>/dev/null; then
		kill "${server_pid}" 2>/dev/null || true
	fi
	exit "${status}"
}
trap cleanup EXIT INT TERM HUP

PORT="${PORT:-$((8000 + RANDOM % 1000))}"
./build_github_pages.sh

if command -v open >/dev/null 2>&1 && [ -t 0 ]; then
	(sleep 1 && open "http://localhost:${PORT}/") &
	opener_pid=$!
fi

(source source_me.sh && python3 -m http.server "${PORT}" --directory dist) &
server_pid=$!
wait "${server_pid}"
wait_status=$?
exit "${wait_status}"
