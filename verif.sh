#!/bin/bash
# Usage : ./verif.sh /path

dossier="${1:-.}"

find "$dossier" -type f -iname '*.png' -print0 | while IFS= read -r -d '' img; do
    xml="${img%.*}.xml"
    if [ ! -f "$xml" ]; then
        echo "Missing XML for : $img"
    fi
done
