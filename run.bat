@echo off
echo Ejecutando macro-listas ...
cd /d "%~dp0"

:: Pedir número al usuario
set /p NUM=Ingrese la diferencia de dias con la que comparar para mostrar los cambios de precios (por defecto 7): 

:: Si no se ingresó nada, usar 7
if "%NUM%"=="" set NUM=7

:: Crear entorno virtual si no existe
if not exist venv (
    echo Creando entorno virtual...
    python -m venv venv
)

:: Activar entorno y ejecutar Python con el número como argumento
call venv\Scripts\activate
pip install -r config/requirements.txt >nul
python scripts/main.py %NUM%

:: Actualizar el config de los grupos de venta y articulos

cd web/config/ 
git add .
git commit -m "Actualizacion de configuracion"
git push -u origin main


cd ..

cd mayorista/

git add .
git commit -m "Actualizacion de precios"
git push -u origin main

cd ..

cd minorista/

git add .
git commit -m "Actualizacion de precios"
git push -u origin main
cd ..

cd ventas_minorista/

git add .
git commit -m "Actualizacion de precios"
git push -u origin main


echo.
echo Tarea completada. Presiona una tecla para salir.
pause >nul
