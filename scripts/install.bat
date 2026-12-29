@REM Copyright 2023, 2026 Pierre Halipré
@REM 
@REM This file is part of Balade dans la clairière.
@REM 
@REM Balade dans la clairière is free software: you can redistribute it and/or
@REM modify it under the terms of the GNU General Public License as published
@REM by the Free Software Foundation, either version 3 of the License, or (at
@REM your option) any later version.
@REM 
@REM Balade dans la clairière is distributed in the hope that it will be
@REM useful, but WITHOUT ANY WARRANTY; without even the implied warranty of
@REM MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General
@REM Public License for more details.
@REM 
@REM You should have received a copy of the GNU General Public License along
@REM with Balade dans la clairière. If not, see
@REM <https://www.gnu.org/licenses/>.

@echo off
setlocal
cd /d "%~dp0"

set "PATH_VENV=..\.venv"
set "PATH_PYTHON=..\.venv\Scripts\python.exe"
set "PYCODESTYLE=pycodestyle==2.15.0"
set "PYGAME_CE=pygame-ce==2.5.8"
set "PYINSTALLER=pyinstaller==6.22.3"
set "PYLINT=pylint==4.1.3"

py -3.15 -m venv "%PATH_VENV%"

if %ERRORLEVEL% equ 0 (
    "%PATH_PYTHON%" -m pip install --upgrade pip
    "%PATH_PYTHON%" -m pip install ^
        "%PYCODESTYLE%" ^
        "%PYGAME_CE%" ^
        "%PYINSTALLER%" ^
        "%PYLINT%"
)

pause
