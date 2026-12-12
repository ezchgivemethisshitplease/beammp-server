#!/bin/sh
set -eu
python3 /app/setup.py
exec /usr/local/bin/BeamMP-Server
