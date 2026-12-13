# Native scenery build only. Does not install or change game settings.
[CmdletBinding()]
param(
    [string]$Python = 'work\env\Scripts\python.exe',
    [string]$Blender = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe',
    [string]$SDK = 'C:\MSFS 2024 SDK',
    [switch]$Materials,
    [switch]$SkipCompile,
    [switch]$Steam,
    [switch]$VerifyOnly
)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
Push-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
$oldPython=$env:PYTHONUTF8
$oldResources=$env:BLENDER_USER_RESOURCES
$oldExtensions=$env:BLENDER_USER_EXTENSIONS
try {
    $env:PYTHONUTF8='1'
    $env:BLENDER_USER_RESOURCES="$pwd\work\blender-profile"
    $env:BLENDER_USER_EXTENSIONS="$pwd\work\blender-profile\extensions"
    $null=New-Item -ItemType Directory -Path 'work' -Force
    $Python=(Resolve-Path -LiteralPath $Python).Path
    function Invoke-CTUStage([string]$Program, [string[]]$Flags, [string]$Label) {
        $log=Join-Path "$pwd\work" "$Label.log"
        Write-Host ("[{0}] {1}" -f (Get-Date -Format HH:mm:ss),$Label)
        & $Program @Flags *> $log
        if($LASTEXITCODE -ne 0){Get-Content -LiteralPath $log -Tail 15; throw "$Label failed. See $log"}
        Get-Content -LiteralPath $log -Tail 3
    }
    if ($VerifyOnly) {
        Invoke-CTUStage $Python @('src/verify.py') 'verifyonly'
        return
    }
    $Blender=(Resolve-Path -LiteralPath $Blender).Path
    $tools=Join-Path $SDK 'Tools\bin'
    $schema=(Resolve-Path -LiteralPath (Join-Path $tools 'bglcomp.xsd')).Path
    if (!$SkipCompile) {
        $exe=(Resolve-Path -LiteralPath (Join-Path $tools 'fspackagetool.exe')).Path
        if (Get-Process FlightSimulator2024 -ErrorAction SilentlyContinue) {throw 'Simulator is open. Use -SkipCompile to export only.'}
    }
    if ($Materials) {Invoke-CTUStage $Python @('src/materials.py') 'materials'}
    Invoke-CTUStage $Python @('src/build.py') 'build'
    & ./src/build_guidance.ps1 -SdkRoot $SDK -Python $Python
    Invoke-CTUStage $Python @('src/msfs.py') 'msfs'
    $settings=[System.Xml.XmlReaderSettings]::new()
    $settings.ValidationType=[System.Xml.ValidationType]::Schema
    $null=$settings.Schemas.Add($null,$schema)
    $reader=[System.Xml.XmlReader]::Create((Resolve-Path 'MSFS/PackageSources/Airports/airport.xml').Path,$settings)
    try {while ($reader.Read()) {}} finally {$reader.Close()}
    $base=@('--background','--factory-startup','--python-exit-code','1','-P','src/blender.py','--')
    Invoke-CTUStage $Blender ($base+@('routes','save')) 'save'
    Invoke-CTUStage $Blender ($base+@('fromgltf','bridgecheck')) 'roundtrip'
    if ($SkipCompile) {return}
    if (Get-Process FlightSimulator2024 -ErrorAction SilentlyContinue) {throw 'Simulator is now open. Skipping SDK build.'}
    $sdkArgs=@(('"{0}"' -f (Resolve-Path 'MSFS/ZUUU.xml').Path),'-nopause','-rebuild')
    if($Steam){$sdkArgs+='-forcesteam'}
    $proc=Start-Process -FilePath $exe -ArgumentList $sdkArgs -WorkingDirectory (Resolve-Path MSFS).Path -WindowStyle Hidden -RedirectStandardOutput "$pwd/work/compile.log" -RedirectStandardError "$pwd/work/compile-err.log" -PassThru -Wait
    $report=[xml](Get-Content -LiteralPath 'MSFS/_PackageInt/_RPTErrors.xml' -Raw)
    if($proc.ExitCode -ne 0 -or $report.SelectNodes('//Location').Count -gt 0){throw 'SDK build failed. Check MSFS/_PackageInt/_RPTErrors.xml and work/compile*.log.'}
    Invoke-CTUStage $Python @('src/verify.py','--zip') 'verifyall'
} finally {
    $env:PYTHONUTF8=$oldPython
    $env:BLENDER_USER_RESOURCES=$oldResources
    $env:BLENDER_USER_EXTENSIONS=$oldExtensions
    Pop-Location
}
