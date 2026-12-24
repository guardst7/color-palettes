@echo off
py -3 -B "%~dp0gallery.py"
if errorlevel 1 pause
