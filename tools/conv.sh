#!/bin/bash
# conv.sh liste.json sortie.jsonl : relance après un fichier qui fait planter le moteur SVG
for i in $(seq 60); do node "$(dirname "$0")/svg2webp.mjs" "$1" "$2" 2>/dev/null | tail -1 | grep -q FINI && break; done; echo TERMINE "$1"
