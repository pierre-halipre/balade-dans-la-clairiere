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

set "PATH_PYTHON=..\.venv\Scripts\python.exe"
set "PATH_SRC=..\src"
set "DISABLE_1=missing-class-docstring"
set "DISABLE_2=missing-function-docstring"
set "DISABLE_3=missing-module-docstring"

for %%F in ("%PATH_SRC%\*.py") do (
    if exist "%%~fF" (
        "%PATH_PYTHON%" -m pylint ^
            "%%~fF" ^
            --disable="%DISABLE_1%","%DISABLE_2%","%DISABLE_3%" ^
            --msg-template="{line}:{column}: {msg_id}: {msg}" ^
            --recursive=true ^
            --reports=false ^
            --score=false ^
            --unsafe-load-any-extension=true

        "%PATH_PYTHON%" -m pycodestyle ^
            "%%~fF" ^
            --format="%%(row)d:%%(col)d: %%(code)s: %%(text)s" ^
            --show-source
    )
)

pause
