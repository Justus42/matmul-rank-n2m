#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PIP_TARGET
exec python3 -I check.py
