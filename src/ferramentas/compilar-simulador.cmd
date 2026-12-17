@echo off
rem Compila o simulador (PC). Log em src\simulador\build.log; a ultima linha e "EXIT n" (0 = ok).
rem Requer Visual Studio Build Tools 2022 (C++) e o Rust em %USERPROFILE%\.cargo\bin.
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set PATH=%USERPROFILE%\.cargo\bin;%PATH%
cd /d "%~dp0..\simulador"
cargo build --release > build.log 2>&1
echo EXIT %ERRORLEVEL% >> build.log
