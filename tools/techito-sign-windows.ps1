#requires -Version 5.1
<#
Firma binarios propios de TECHITO usando un certificado Authenticode ya
aprovisionado en el almacén del usuario (proveedor hardware/remoto compatible).
No genera certificados autofirmados ni exporta claves privadas.
#>
[CmdletBinding()]
param(
  [Parameter(Mandatory)][string[]]$Path,
  [Parameter(Mandatory)][ValidatePattern('^[A-Fa-f0-9]{40}$')][string]$Thumbprint,
  [Parameter(Mandatory)][uri]$TimestampUrl,
  [Parameter(Mandatory)][string]$SignTool
)
$ErrorActionPreference = 'Stop'
if ($TimestampUrl.Scheme -notin @('https','http')) { throw 'Se requiere un servidor RFC 3161 de la autoridad certificadora.' }
$signToolPath = (Get-Item -LiteralPath $SignTool).FullName
$cert = Get-Item -LiteralPath "Cert:\CurrentUser\My\$Thumbprint"
if (-not $cert.HasPrivateKey -or $cert.NotAfter -le (Get-Date) -or $cert.NotBefore -gt (Get-Date)) {
  throw 'Certificado no vigente o clave no accesible por el proveedor de firma.'
}
if (-not ($cert.EnhancedKeyUsageList | Where-Object { $_.ObjectId.Value -eq '1.3.6.1.5.5.7.3.3' })) {
  throw 'El certificado no está autorizado para firma de código.'
}
foreach ($file in $Path) {
  $item = Get-Item -LiteralPath $file
  if ($item.PSIsContainer -or $item.Extension -notin @('.exe','.dll','.msi')) {
    throw "Archivo no admitido: $file"
  }
  & $signToolPath sign /fd SHA256 /sha1 $cert.Thumbprint /s My /tr $TimestampUrl.AbsoluteUri /td SHA256 $item.FullName
  if ($LASTEXITCODE -ne 0) { throw "SignTool falló: $file" }
  & $signToolPath verify /pa /all /v $item.FullName
  if ($LASTEXITCODE -ne 0) { throw "Verificación Authenticode falló: $file" }
  $sig = Get-AuthenticodeSignature -LiteralPath $item.FullName
  if ($sig.Status -ne 'Valid' -or $sig.SignerCertificate.Thumbprint -ne $cert.Thumbprint -or -not $sig.TimeStamperCertificate) {
    throw "Firma, identidad o sello temporal no válido: $file"
  }
  Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256
}
