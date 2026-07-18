@echo off
rem =====================================================================
rem  CAI DAT BO NAO THU HAI - double-click file nay la xong.
rem  (File .bat vi Windows mo file .ps1 bang Notepad khi double-click,
rem   va ExecutionPolicy mac dinh chan script - .bat vuot ca hai.)
rem =====================================================================
chcp 65001 >nul
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\install.ps1"
if errorlevel 1 (
  echo.
  echo  Cai dat gap loi - chup man hinh nay va gui cho nguoi ho tro.
  pause
)
