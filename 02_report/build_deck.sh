#!/bin/sh
# Build the executive deck. PPTX_SKILL must point at the pptx skill directory (for apply_theme.js).
cd "$(dirname "$0")" && ../.venv/bin/python make_deck_data.py && NODE_PATH="$PWD/node_modules" node build_deck.js
