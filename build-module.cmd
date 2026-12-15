@echo off
setlocal
cd /d "%~dp0"
for /f "usebackq delims=" %%i in (`"%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe" -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set "CLOCK_VS=%%i"
if not defined CLOCK_VS exit /b 1
call "%CLOCK_VS%\VC\Auxiliary\Build\vcvars64.bat" || exit /b 1
if not exist build mkdir build
pushd build || exit /b 1
cl /nologo /W4 /WX /MT /O2 /EHsc /std:c++20 /utf-8 /DWIN32_LEAN_AND_MEAN /LD ..\src\clock_module.cpp /Fe:module.dll || exit /b 1
popd
set "ICEBORN_CLOCK_TEST_DLL=build\module.dll"
python -B -m unittest discover -s tests -v
exit /b %errorlevel%
