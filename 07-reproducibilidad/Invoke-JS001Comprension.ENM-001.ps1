#Requires -Version 7.0
[CmdletBinding(DefaultParameterSetName = 'Session')]
param(
    [Parameter(Mandatory, ParameterSetName = 'Session')] [ValidateSet('Prepare', 'Run')] [string] $Mode,
    [Parameter(Mandatory, ParameterSetName = 'Session')] [string] $SessionDirectory,
        [ValidateSet('QW-NEW-01', 'QW-NEW-02', 'QW-NEW-03', 'QW-NEW-04', 'QW-NEW-05', 'QW-NEW-06', 'QW-NEW-07', 'QW-NEW-08', 'QW-NEW-09', 'QW-NEW-10', 'QW-NEW-11', 'QW-NEW-12')] [string] $Template = 'QW-NEW-01',
    [Parameter(Mandatory, ParameterSetName = 'Verification')] [switch] $VerifyTemplates
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$utf8 = [Text.UTF8Encoding]::new($false, $true)
$api = 'http://127.0.0.1:11434/api'
$modelName = 'qwen3.5:4b'
$catalog = '04-prompts/prompts-qwen.md'
$cases = @{
    'JS-001' = @{ Source = '03-codigo-pruebas/javascript/JS-001 — Registro de usuarios.js'; Language = 'javascript'; Archive = 'codigo-original.js'; Hash = 'c9359363e85fd1b509e65463b60260d0fc34ff5720634186e04cb32827ff4c3b' }
    'JAVA-001' = @{ Source = '03-codigo-pruebas/Java/JavaHoraActual.java'; Language = 'java'; Archive = 'codigo-original.java'; Hash = '0e53943d009385b69d427fe609cf54d00de888a3fd335c05eb2fbe7e4219549c' }
    'JS-003' = @{ Source = '03-codigo-pruebas/javascript/JS-003-codigo-pruebas.js'; Language = 'javascript'; Archive = 'codigo-original.js'; Hash = '08bf6e42759ee2971290714e5b2615ee5660ae7c1466286c054d6c1af6c30478'; Length = 279 }
    'PY-001' = @{ Source = '03-codigo-pruebas/Python/03-codigo-prueba.py'; Language = 'python'; Archive = 'codigo-original.py'; Hash = '06cc606c66a96ec3b41573d9afa51f9c8c38c4db11fa5908015b5269b33674af'; Length = 319 }
}
$templateCases = [ordered]@{
    'QW-NEW-01' = 'JS-001'; 'QW-NEW-02' = 'JAVA-001'
    'QW-NEW-03' = 'JS-001'; 'QW-NEW-04' = 'JS-001'
    'QW-NEW-05' = 'JS-003'; 'QW-NEW-06' = 'JS-003'
    'QW-NEW-07' = 'JS-003'; 'QW-NEW-08' = 'JS-003'
    'QW-NEW-09' = 'PY-001'; 'QW-NEW-10' = 'PY-001'
    'QW-NEW-11' = 'PY-001'; 'QW-NEW-12' = 'PY-001'
}
$caseId = $templateCases[$Template]
$definition = $cases[$caseId]
$source = $definition.Source
$archiveName = $definition.Archive
$checkModel = $caseId -in 'JS-003', 'PY-001'
# ENM-001: las tres plantillas pendientes utilizan Ollama 0.40.19.
$expectedOllamaVersion = if ($Template -in 'QW-NEW-10', 'QW-NEW-11', 'QW-NEW-12') {
    '0.40.19'
} else {
    '0.40.18'
}

function Get-SourceHash([byte[]] $Code) {
    [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($Code)).ToLowerInvariant()
}

function Get-EffectivePrompt([string] $TemplateId, [hashtable] $Definition, [byte[]] $Code) {
    $text = [IO.File]::ReadAllText((Join-Path $root $catalog), $utf8)
    $pattern = '(?m)^### {0} — [^\r\n]+\r?\n(?:(?!^### )[^\r\n]*\r?\n)*?^````text\r?\n(?<template>[\s\S]*?)^````\r?$' -f [regex]::Escape($TemplateId)
    $match = [regex]::Match($text, $pattern)
    $marker = '{{CODIGO_ORIGINAL}}'
    $body = $match.Groups['template'].Value
    $fence = '```' + $Definition.Language
    if (!$match.Success -or [regex]::Matches($body, [regex]::Escape($marker)).Count -ne 1 -or
        $body -cnotmatch ('(?m)^{0}\r?$' -f [regex]::Escape($fence))) {
        throw "No se pudo extraer $TemplateId con su lenguaje y un único marcador."
    }
    $body.Replace($marker, $utf8.GetString($Code))
}

if ($VerifyTemplates) {
    foreach ($id in $templateCases.Keys) {
        $resolvedCase = $templateCases[$id]
        $resolved = $cases[$resolvedCase]
        $sessionId = "$resolvedCase-$id-01"
        $historical = $resolvedCase -ne 'PY-001'
        $archivedDir = Join-Path $PSScriptRoot "sesiones/$sessionId"
        $path = if ($historical) { Join-Path $archivedDir $resolved.Archive } else { Join-Path $root $resolved.Source }
        $bytes = [IO.File]::ReadAllBytes($path)
        if ((Get-SourceHash $bytes) -cne $resolved.Hash) { throw "Original distinto para $id." }
        $effective = Get-EffectivePrompt $id $resolved $bytes
        if ($historical -or $id -eq 'QW-NEW-09') {
            $archived = [IO.File]::ReadAllBytes((Join-Path $archivedDir 'prompt.txt'))
            if ([Convert]::ToBase64String($utf8.GetBytes($effective)) -cne [Convert]::ToBase64String($archived)) {
                throw "El prompt reconstruido difiere de la captura $sessionId."
            }
        }
        $verification = if ($historical -or $id -eq 'QW-NEW-09') { 'prompt archivado idéntico' } else { 'original y plantilla verificados' }
        Write-Output "$sessionId | $($resolved.Source) | $($resolved.Archive) | $verification"
    }
    return
}

$dir = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($SessionDirectory)
$manifest = Join-Path $dir 'manifiesto-sha256.txt'

function Save-Text([string] $Name, [string] $Text) {
    [IO.File]::WriteAllText((Join-Path $dir $Name), $Text, $utf8)
}

function Update-Manifest {
    $entries = Get-ChildItem -LiteralPath $dir -File | Where-Object FullName -ne $manifest |
        Sort-Object Name | ForEach-Object {
            '{0}  {1}' -f (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant(), $_.Name
        }
    Save-Text 'manifiesto-sha256.txt' (($entries -join "`n") + "`n")
}

if ($Mode -eq 'Prepare') {
    if (Test-Path -LiteralPath $dir) { throw 'La carpeta de sesión debe ser nueva.' }
    $code = [IO.File]::ReadAllBytes((Join-Path $root $source))
    $sourceHash = Get-SourceHash $code
    if ($Template -eq 'QW-NEW-03') {
        $baseline = Join-Path $PSScriptRoot 'sesiones/JS-001-QW-NEW-01-01'
        $baselineHash = (Get-FileHash -LiteralPath (Join-Path $baseline $archiveName) -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($sourceHash -cne $baselineHash -or
            "$baselineHash  $archiveName" -cnotin (Get-Content -LiteralPath (Join-Path $baseline 'manifiesto-sha256.txt'))) {
            throw "Original JS-001 distinto o no acreditado. Fuente: $sourceHash; captura previa: $baselineHash."
        }
    }
    if ($Template -eq 'QW-NEW-04') {
        $expectedHash = $definition.Hash
        if ($sourceHash -cne $expectedHash) { throw "Original JS-001 distinto: $sourceHash." }
        foreach ($previous in 'JS-001-QW-NEW-01-01', 'JS-001-QW-NEW-03-01') {
            $previousDir = Join-Path $PSScriptRoot "sesiones/$previous"
            $archivedHash = (Get-FileHash -LiteralPath (Join-Path $previousDir $archiveName) -Algorithm SHA256).Hash.ToLowerInvariant()
            if ($archivedHash -cne $expectedHash -or
                "$expectedHash  $archiveName" -cnotin (Get-Content -LiteralPath (Join-Path $previousDir 'manifiesto-sha256.txt'))) {
                throw "Original archivado distinto o no acreditado en $previous."
            }
        }
    }
    if ($checkModel -and ($code.Length -ne $definition.Length -or $sourceHash -cne $definition.Hash)) {
        throw "El original $caseId no coincide con el protocolo: $sourceHash."
    }
    $prompt = Get-EffectivePrompt $Template $definition $code
    $clientVersion = (& ollama --version | Out-String).Trim()
    if ($LASTEXITCODE -ne 0) { throw 'No se pudo consultar la CLI de Ollama.' }
    $version = Invoke-RestMethod "$api/version" -NoProxy -TimeoutSec 15
    $tags = Invoke-RestMethod "$api/tags" -NoProxy -TimeoutSec 15
    $model = @($tags.models | Where-Object name -eq $modelName)
    if ($model.Count -ne 1 -or !$model[0].digest) { throw 'No se encontró el modelo con un digest verificable.' }
    if ($Template -eq 'QW-NEW-03') {
        foreach ($previous in 'JS-001-QW-NEW-01-01', 'JAVA-001-QW-NEW-02-01') {
            $previousDir = Join-Path $PSScriptRoot "sesiones/$previous"
            $previousEnv = Get-Content -LiteralPath (Join-Path $previousDir 'entorno.json') -Raw | ConvertFrom-Json
            $previousModel = Get-Content -LiteralPath (Join-Path $previousDir 'modelo.json') -Raw | ConvertFrom-Json
            if ($version.version -cne $previousEnv.ollama_servidor -or
                $clientVersion -cne $previousEnv.ollama_cliente -or
                $model[0].digest -cne $previousModel.instalado.digest) {
                throw "El cliente, el servidor o el digest no coinciden con $previous."
            }
        }
    }
    if (($Template -eq 'QW-NEW-04' -or $checkModel) -and (
        $clientVersion -cne "ollama version is $expectedOllamaVersion" -or
        $version.version -cne $expectedOllamaVersion -or
        $model[0].details.quantization_level -cne 'Q4_K_M' -or
        $model[0].digest -cne 'd8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04')) {
        throw "La versión de Ollama, la cuantización o el digest difieren del protocolo $Template."
    }
    # /api/show consulta metadatos; no genera texto ni descarga el modelo.
    $details = Invoke-RestMethod "$api/show" -Method Post -NoProxy -TimeoutSec 30 `
        -ContentType 'application/json' -Body (@{ model = $modelName } | ConvertTo-Json -Compress)
    if ('thinking' -notin $details.capabilities) { throw 'El modelo no anuncia la capacidad thinking.' }

    New-Item -ItemType Directory -Path $dir | Out-Null
    [IO.File]::WriteAllBytes((Join-Path $dir $archiveName), $code)
    Save-Text 'prompt.txt' $prompt
    Save-Text 'solicitud.json' ([ordered]@{
        model = $modelName; prompt = $prompt; think = $false; stream = $false
        options = [ordered]@{ temperature = 0; seed = 27; top_k = 20; top_p = 0.95; num_ctx = 8192; num_predict = 3072 }
    } | ConvertTo-Json -Depth 6)
    Save-Text 'entorno.json' ([ordered]@{
        plantilla = $Template; catalogo = $catalog; original = $source
        preparada_utc = [DateTimeOffset]::UtcNow.ToString('o'); estado = 'preparada; no ejecutada'
        servidor = $api; ollama_cliente = $clientVersion; ollama_servidor = $version.version
        powershell = $PSVersionTable.PSVersion.ToString(); sistema = [Environment]::OSVersion.VersionString
    } | ConvertTo-Json)
    Save-Text 'modelo.json' ([ordered]@{ instalado = $model[0]; detalles = $details } | ConvertTo-Json -Depth 100)
    Update-Manifest
    Write-Output "Preparada sin inferencia: $dir"
    return
}

foreach ($name in 'respuesta.json', 'respuesta.md', 'ejecucion.json') {
    if (Test-Path -LiteralPath (Join-Path $dir $name)) { throw 'Ya existe un intento. Prepare otra carpeta.' }
}
$files = $archiveName, 'prompt.txt', 'solicitud.json', 'entorno.json', 'modelo.json'
foreach ($name in $files) {
    $path = Join-Path $dir $name
    $hash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    if ("$hash  $name" -cnotin (Get-Content -LiteralPath $manifest)) { throw "Huella no válida: $name" }
}
$request = Get-Content (Join-Path $dir 'solicitud.json') -Raw | ConvertFrom-Json
$environment = Get-Content (Join-Path $dir 'entorno.json') -Raw | ConvertFrom-Json
if ($environment.plantilla -cne $Template) { throw 'La plantilla no coincide con la sesión preparada.' }
$snapshot = Get-Content (Join-Path $dir 'modelo.json') -Raw | ConvertFrom-Json
$current = Invoke-RestMethod "$api/version" -NoProxy -TimeoutSec 15
$models = Invoke-RestMethod "$api/tags" -NoProxy -TimeoutSec 15
if ($current.version -ne $environment.ollama_servidor -or
    !($models.models | Where-Object { $_.name -eq $request.model -and $_.digest -eq $snapshot.instalado.digest })) {
    throw 'Cambió la versión del servidor o el digest del modelo. Prepare otra sesión.'
}
if ($caseId -eq 'PY-001' -and (Get-SourceHash ([IO.File]::ReadAllBytes((Join-Path $dir $archiveName)))) -cne $definition.Hash) {
    throw "El original archivado no coincide con el protocolo $caseId."
}
if ($checkModel) {
    $clientVersion = (& ollama --version | Out-String).Trim()
    if ($LASTEXITCODE -ne 0 -or $clientVersion -cne "ollama version is $expectedOllamaVersion" -or
        $current.version -cne $expectedOllamaVersion -or
        !($models.models | Where-Object { $_.name -ceq 'qwen3.5:4b' -and
            $_.digest -ceq 'd8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04' -and
            $_.details.quantization_level -ceq 'Q4_K_M' })) {
        throw "Los metadatos actuales no coinciden con el protocolo $caseId."
    }
}
if ($request.prompt -cne [IO.File]::ReadAllText((Join-Path $dir 'prompt.txt'), $utf8)) { throw 'El prompt y la solicitud difieren.' }

$log = [ordered]@{ inicio_utc = [DateTimeOffset]::UtcNow.ToString('o'); estado = 'intento iniciado' }
Save-Text 'ejecucion.json' ($log | ConvertTo-Json)
try {
    $output = Join-Path $dir 'respuesta.json'
    $http = Invoke-WebRequest "$api/generate" -Method Post -NoProxy -TimeoutSec 600 `
        -ContentType 'application/json; charset=utf-8' -InFile (Join-Path $dir 'solicitud.json') `
        -OutFile $output -PassThru -SkipHttpErrorCheck
    $log.http = [int] $http.StatusCode
    if ($log.http -ne 200) { throw "Ollama devolvió HTTP $($log.http). Consulte respuesta.json." }
    $response = Get-Content -LiteralPath $output -Raw | ConvertFrom-Json
    $log.done = $response.done
    $log.done_reason = $response.done_reason
    if ($response.error -or !$response.done -or [string]::IsNullOrWhiteSpace($response.response)) {
        throw 'Respuesta ausente, incompleta o con error. Consulte respuesta.json.'
    }
    Save-Text 'respuesta.md' ([string] $response.response)
    $log.estado = if ($response.done_reason -eq 'stop') { 'completada' } else { 'requiere revisión; verificar truncamiento' }
}
catch {
    $log.estado = 'fallida'; $log.error = $_.Exception.Message
    throw
}
finally {
    $log.fin_utc = [DateTimeOffset]::UtcNow.ToString('o')
    Save-Text 'ejecucion.json' ($log | ConvertTo-Json)
    Update-Manifest
}
