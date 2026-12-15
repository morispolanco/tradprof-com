@echo off
chcp 65001 >nul
title TRADPROF - sitio local
cd /d "%~dp0"
where py >nul 2>&1 && (py -3 servir.py & goto :fin)
where python >nul 2>&1 && (python servir.py & goto :fin)
echo No se encontro Python 3. Tambien puede subir esta carpeta a cualquier hosting estatico.
pause
:fin
