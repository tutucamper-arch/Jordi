#!/bin/bash
# Regenera las 13 plantillas y el zip. Uso: ./build_todo.sh [carpeta con views.json y proto.css]
set -e; cd "$(dirname "$0")"; SRC=${1:-fuente}
python3 build_inicio.py iconos.svg estilos.css rutas.html tutucamper-inicio-v10.json >/dev/null
python3 -c "import json;d=json.load(open('tutucamper-inicio-v10.json'));d['title']='TutuCamper · Inicio';json.dump(d,open('paginas/inicio.json','w'),ensure_ascii=False)"
python3 build_paginas.py "$SRC" >/dev/null
python3 build_cabecera.py >/dev/null
python3 nbsp.py paginas/*.json
rm -f tutucamper-web-completa.zip; (cd paginas && zip -q -9 ../tutucamper-web-completa.zip *.json)
echo "OK: $(ls paginas/*.json | wc -l) plantillas en tutucamper-web-completa.zip"
