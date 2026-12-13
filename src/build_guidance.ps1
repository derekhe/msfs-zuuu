# Use the SDK's WASI headers, compiler, runtime, version stamps and airport callbacks.
[CmdletBinding()]
param([string]$SdkRoot=$env:MSFS2024_SDK,[string]$Python='work\env\Scripts\python.exe',[switch]$CompileOnly)
$ErrorActionPreference='Stop'
Set-Location (Resolve-Path (Join-Path $PSScriptRoot '..'))
$wasm=Join-Path $SdkRoot 'WASM'
$llvm=Join-Path $wasm 'llvm\bin'
$sys=Join-Path $wasm 'wasi-sysroot'
$lib=Join-Path $sys 'lib\wasm32-wasi'
if(!$CompileOnly){
    & $Python src/guide_points.py
    if($LASTEXITCODE){throw 'Could not load airport parking points'}
}
$cpp='src/airport_guidance.cpp'
$output='work/guidance/ctu_airport'
# Match SimpleWasmAirport.vcxproj's BufferSecurityCheck setting explicitly.
# clang-cl otherwise emits a reference to the non-existent host function
# env.__stack_chk_fail even with /clang:-fno-stack-protector. The WASM
# linker's SDK --stack-guard-page check remains in effect.
$args1=@('/nologo','/O2','/GS-','/c','/std:c++17','/Zc:__cplusplus','--target=wasm32-unknown-wasi','/D_WINDLL','/D_MSFS_WASM','/DNDEBUG',
    "/I$wasm\include",'/Iwork\guidance',"/clang:--sysroot=$sys",'/clang:-fstack-size-section','/clang:-mbulk-memory','/clang:-fvisibility=hidden',
    '/clang:-ffunction-sections','/clang:-fdata-sections','/clang:-fno-stack-protector','/clang:-fno-exceptions','/clang:-fms-extensions',
    '/clang:-fwritable-strings','-Wno-unused-command-line-argument','-Werror=return-type',"/Fo$output.obj",$cpp)
& "$llvm\clang-cl.exe" @args1
if($LASTEXITCODE){throw 'Airport guidance source failed to compile'}
$exports=@('malloc','free','__wasm_call_ctors','mallinfo','mchunkit_begin','mchunkit_next','get_pages_state','mark_decommit_pages','GetSimConnectVersion','GetExtensionVersion','GetExtensionVersionBuffer','AirportInit','AirportUpdate','AirportKill')
$args2=@('--no-entry','--allow-undefined','--export-table','--export-dynamic','--stack-guard-page','--gc-sections','--strip-debug','-o',"$output.wasm","$output.obj")
foreach($item in $exports){$args2+="--export=$item"}
$args2+=@('-L',$lib,'-lc++','-lc++abi','-lc',"$lib\libclang_rt.builtins-wasm32.a",'-lc',"$wasm\WasmVersions\MSFS_WasmVersions.a")
& "$llvm\wasm-ld.exe" @args2
if($LASTEXITCODE){throw 'Airport guidance module failed to link'}
if(!$CompileOnly){
    & node.exe src/guide_test.cjs
    if($LASTEXITCODE){throw 'Guidance module failed replay'}
}

