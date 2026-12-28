#!/bin/zsh -l
# Doppio clic: aspetta la ST500 e carica gli stili nuovi (solo in RAM).
cd "${0:A:h}" || exit 1
python3 -B analisi/studio/prove-usb/carica_stili.py "$@"
esito=$?
print; [[ -t 0 ]] && read -k1 "?Premi un tasto per chiudere."
exit $esito
