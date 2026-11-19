# Supabase bazasining to'liq zaxira nusxasini kompyuterga saqlaydi.
#
# Ishlatish (engtech papkasida):
#   powershell -ExecutionPolicy Bypass -File backup_db.ps1
#
# Natija: backups\YYYY-MM-DD_HHmm\ papkasida
#   database.sql  - PostgreSQL SQL nusxa (istalgan PostgreSQL serverga tiklanadi)
#   data.json     - Django nusxa (python manage.py loaddata bilan yuklanadi)

$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

$PgDump = "C:\Program Files\PostgreSQL\18\bin\pg_dump.exe"
$Python = Join-Path $PSScriptRoot "venv\Scripts\python.exe"

# .env dan DATABASE_URL ni o'qish
$line = Get-Content ".env" | Where-Object { $_ -match '^DATABASE_URL=' } | Select-Object -First 1
if (-not $line) { throw ".env faylida DATABASE_URL topilmadi" }
$dbUrl = $line.Substring("DATABASE_URL=".Length).Trim().Trim('"').Trim("'")

# pg_dump Supabase'ning transaction pooler'i (6543) bilan ishlamaydi,
# shuning uchun session pooler (5432) ishlatiladi
$dumpUrl = $dbUrl -replace '\.pooler\.supabase\.com:6543', '.pooler.supabase.com:5432'

$stamp = Get-Date -Format "yyyy-MM-dd_HHmm"
$dir = Join-Path $PSScriptRoot "backups\$stamp"
New-Item -ItemType Directory -Force -Path $dir | Out-Null

Write-Host "1/2 PostgreSQL SQL nusxa olinmoqda..."
& $PgDump --dbname=$dumpUrl --schema=public --no-owner --no-privileges --file="$dir\database.sql"
if ($LASTEXITCODE -ne 0) { throw "pg_dump xato bilan tugadi" }

Write-Host "2/2 Django JSON nusxa olinmoqda..."
& $Python manage.py dumpdata --natural-foreign `
    --exclude contenttypes --exclude auth.permission `
    --exclude admin.logentry --exclude sessions `
    --indent 1 -o "$dir\data.json"
if ($LASTEXITCODE -ne 0) { throw "dumpdata xato bilan tugadi" }

Get-ChildItem $dir | ForEach-Object {
    "{0,-14} {1,8:N0} KB" -f $_.Name, ($_.Length / 1KB)
}
Write-Host "Tayyor: $dir"
