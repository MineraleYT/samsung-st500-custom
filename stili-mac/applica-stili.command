#!/bin/zsh -l
# Doppio clic: scegli una cartella di foto, le copie vanno nella sottocartella "stili".
cd "${0:A:h}" || exit 1
c=$(osascript -e 'POSIX path of (choose folder with prompt "Scegli la cartella con le foto")') || exit 0
uv run stili.py "$c" && open "$c/stili"
print; read -k1 "?Premi un tasto per chiudere."
