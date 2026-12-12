#!/bin/sh
set -eu
/app/setup.sh
exec /usr/local/bin/BeamMP-Server
