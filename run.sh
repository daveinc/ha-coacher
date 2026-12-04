#!/usr/bin/with-contenv bashio
set -e

mkdir -p /data
exec python3 /app/server.py
