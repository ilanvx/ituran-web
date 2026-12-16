@echo off
rem Opens the Ituran site in the browser through a small local web server,
rem so embedded YouTube videos can play inside the pages.
rem Keep this window open while browsing. Close it to stop the server.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\serve.ps1"
pause
