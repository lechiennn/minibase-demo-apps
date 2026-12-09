#!/bin/sh
# Runs in the web root. Writes the settings the page may show, one per line (the order is used
# by index.html), then serves the page. Everything in config.txt is public: no secrets here.
set -eu

line() { printf '%s' "$1" | tr -d '\r\n'; echo; }

{
  line "${TITLE:-Xin chào Minibase!}"
  line "${MESSAGE:-Ứng dụng đã được triển khai thành công.}"
  line "${COLOR:-#2563eb}"
  line "${MINIBASE_APP_NAME:-local}"
  line "${MINIBASE_COMMIT_SHA:-local}"
  date -u +%Y-%m-%dT%H:%M:%SZ
} > config.txt

echo "listening on port ${PORT:-8080}"
exec httpd -f -v -p "${PORT:-8080}" -h .
