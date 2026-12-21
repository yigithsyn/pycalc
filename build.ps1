[CmdletBinding()]
param(
    [string]$LibreOfficeProgramDir = 'C:\Program Files\LibreOffice\program',
    [string]$LibreOfficeSdkBin = 'C:\Program Files\LibreOffice\sdk\bin',
    [string]$PythonExe
)

$ErrorActionPreference = 'Stop'

$LibreOfficeProgramDir = [System.IO.Path]::GetFullPath($LibreOfficeProgramDir)

if (-not $PythonExe) {
    $PythonExe = Join-Path $LibreOfficeProgramDir 'python-core-3.13.18\bin\python.exe'
}

if (-not [System.IO.Path]::IsPathRooted($PythonExe)) {
    $PythonExe = Join-Path $LibreOfficeProgramDir $PythonExe
}
$PythonExe = [System.IO.Path]::GetFullPath($PythonExe)

$TypesRegistry = Join-Path $LibreOfficeProgramDir 'types.rdb'
$BuildScript = Join-Path $PSScriptRoot 'build.py'

if (-not (Test-Path -LiteralPath $PythonExe -PathType Leaf)) {
    throw "LibreOffice'un gömülü Python'ı bulunamadı: $PythonExe"
}

if (-not (Test-Path -LiteralPath $TypesRegistry -PathType Leaf)) {
    throw "LibreOffice types.rdb bulunamadı: $TypesRegistry"
}

if (-not (Test-Path -LiteralPath $BuildScript -PathType Leaf)) {
    throw "Derleme betiği bulunamadı: $BuildScript"
}

$env:LIBREOFFICE_PROGRAM_DIR = $LibreOfficeProgramDir

if (Test-Path -LiteralPath $LibreOfficeSdkBin -PathType Container) {
    $env:LIBREOFFICE_SDK_BIN = [System.IO.Path]::GetFullPath($LibreOfficeSdkBin)
}

$PythonDir = [System.IO.Path]::GetDirectoryName($PythonExe)
$PythonHome = [System.IO.Path]::GetFullPath((Join-Path $PythonDir '..'))
$PreviousPath = $env:PATH
$PreviousPythonHome = $env:PYTHONHOME
$PreviousUnoPath = $env:URE_BOOTSTRAP

$env:PATH = "$PythonDir;$LibreOfficeProgramDir;$LibreOfficeSdkBin;$env:PATH"
$env:PYTHONHOME = $PythonHome
$env:URE_BOOTSTRAP = "vnd.sun.star.pathname:$LibreOfficeProgramDir\fundamental.ini"

Write-Host "LibreOffice: $LibreOfficeProgramDir"
Write-Host "Python:      $PythonExe"

Push-Location $PSScriptRoot
try {
    & $PythonExe $BuildScript
    if ($LASTEXITCODE -ne 0) {
        $HexExitCode = if ($LASTEXITCODE -lt 0) {
            ('0x{0:X8}' -f ([long]4294967296 + $LASTEXITCODE))
        }
        else {
            ('0x{0:X8}' -f $LASTEXITCODE)
        }

        if ($LASTEXITCODE -eq -1073741515) {
            throw "Python başlatılamadı; LibreOffice DLL bağımlılığı eksik veya PythonHome/PATH yanlış olabilir ($HexExitCode)."
        }

        throw "Derleme başarısız oldu (exit code: $LASTEXITCODE, $HexExitCode)."
    }
}
finally {
    Pop-Location
    $env:PATH = $PreviousPath
    $env:PYTHONHOME = $PreviousPythonHome
    $env:URE_BOOTSTRAP = $PreviousUnoPath
}
