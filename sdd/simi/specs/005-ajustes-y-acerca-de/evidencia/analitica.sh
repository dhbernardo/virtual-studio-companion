#!/usr/bin/env bash
# T117 y T140 (005): la analítica con el motor real al conceder y al desactivar el consentimiento.
#
# Uso (Git Bash, desde esta carpeta): ./analitica.sh <serial>
#
# Con unityDevDebug instalado. Activa el modo de depuración de Analytics y los registros FA y FA-SVC, borra logcat y
# los datos (consentimiento desconocido), concede en Ajustes (marca t117), espera 60 s sin tocar nada y saca las
# líneas «Logging event» posteriores a la marca; elige «Oscuro» y «Claro» y saca los setting_changed. Después
# desactiva (marca t140), recorre la app (analitica.py desactivar), espera 60 s y saca las líneas posteriores a esa
# marca y los screen_view de toda la sesión. Al terminar quita el modo de depuración, borra los datos y captura
# Ajustes. Los extractos quedan en logs/analitica-*.txt.
set -euo pipefail
SERIAL="$1"
export MSYS_NO_PATHCONV=1 PYTHONIOENCODING=utf-8
APP=com.makisimi.app.dev
HERE="$(cd "$(dirname "$0")" && pwd)"
LOGS="$HERE/logs"
mkdir -p "$LOGS"
cd "$HERE"
a() { adb -s "$SERIAL" "$@"; }

# Las líneas de logcat -v time con hora igual o posterior a la marca (mismo día; MM-DD HH:MM:SS.mmm se compara como texto)
after() { awk -v m="$1" 'substr($0,1,18) >= m'; }
dump() { a logcat -d -v time -s FA FA-SVC; }

a shell setprop debug.firebase.analytics.app "$APP"
a shell setprop log.tag.FA VERBOSE
a shell setprop log.tag.FA-SVC VERBOSE
a logcat -c

python analitica.py "$SERIAL" conceder
MARK117="$(tr -d '\r\n' < "$LOGS/t117-marca.txt")"
sleep 60
dump > "$LOGS/analitica-sesion-1.txt"
after "$MARK117" < "$LOGS/analitica-sesion-1.txt" | grep "Logging event" > "$LOGS/analitica-t117-60s.txt" || true
echo "T117, 60 s tras conceder ($MARK117): $(wc -l < "$LOGS/analitica-t117-60s.txt") líneas «Logging event»"
grep -oE "name=[a-z_]+" "$LOGS/analitica-t117-60s.txt" | sort | uniq -c || true

python analitica.py "$SERIAL" tema
sleep 10
dump > "$LOGS/analitica-sesion-2.txt"
after "$MARK117" < "$LOGS/analitica-sesion-2.txt" | grep "Logging event" | grep "setting_changed" \
    > "$LOGS/analitica-t117-tema.txt" || true
echo "T117, tema: $(wc -l < "$LOGS/analitica-t117-tema.txt") setting_changed"
grep -oE "(setting|setting_value)=[a-z_]+" "$LOGS/analitica-t117-tema.txt" || true

python analitica.py "$SERIAL" desactivar
MARK140="$(tr -d '\r\n' < "$LOGS/t140-marca.txt")"
sleep 60
dump > "$LOGS/analitica-sesion-3.txt"
after "$MARK140" < "$LOGS/analitica-sesion-3.txt" | grep "Logging event" > "$LOGS/analitica-t140-60s.txt" || true
echo "T140, tras desactivar ($MARK140): $(wc -l < "$LOGS/analitica-t140-60s.txt") líneas «Logging event»"
cat "$LOGS"/analitica-sesion-*.txt | grep -c "screen_view" > "$LOGS/analitica-screen-view.txt" || true
echo "screen_view en toda la sesión: $(cat "$LOGS/analitica-screen-view.txt")"

a shell setprop debug.firebase.analytics.app .none.
python analitica.py "$SERIAL" cierre
echo "debug.firebase.analytics.app: $(a shell getprop debug.firebase.analytics.app | tr -d '\r')"
