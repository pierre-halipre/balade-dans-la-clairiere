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
set "PATH_DIST=..\dist"
set "PATH_BUILD=..\build"
set "PATH_SPEC=..\balade_dans_la_clairiere.spec"
set "PATH_PYCACHE=..\src\__pycache__"

if exist "%PATH_VENV%" (
    rmdir /s /q "%PATH_VENV%"
)

if exist "%PATH_DIST%" (
    rmdir /s /q "%PATH_DIST%"
)

if exist "%PATH_BUILD%" (
    rmdir /s /q "%PATH_BUILD%"
)

if exist "%PATH_SPEC%" (
    del /q "%PATH_SPEC%"
)

if exist "%PATH_PYCACHE%" (
    rmdir /s /q "%PATH_PYCACHE%"
)

pause
