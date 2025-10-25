#!/bin/bash
# Quick prayer script - run this daily to pray for your friend
# Usage: ./pray.sh [friend's name]

cd "$(dirname "$0")"

if [ -z "$1" ]; then
    python3 daily_prayer.py
else
    python3 daily_prayer.py "$@"
fi
