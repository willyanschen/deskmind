@echo off
rem Compila o firmware do ESP32-S3 (toolchain "esp" do espup + GCC Xtensa no PATH).
rem Log em src\firmware\build.log; a ultima linha e "EXIT n" (0 = ok). Nao grava na placa.
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set PATH=%USERPROFILE%\.cargo\bin;%USERPROFILE%\.rustup\toolchains\esp\xtensa-esp-elf\bin;%PATH%
cd /d "%~dp0..\firmware"
cargo build --release > build.log 2>&1
echo EXIT %ERRORLEVEL% >> build.log
