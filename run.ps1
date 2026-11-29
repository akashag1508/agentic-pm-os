# Windows PowerShell runner.  Usage: .\run.ps1 setup | demo | test | skills
param([Parameter(Mandatory = $true)][ValidateSet("setup", "demo", "test", "skills")][string]$Task)
Set-Location $PSScriptRoot
$py = ".venv\Scripts\python.exe"
switch ($Task) {
  "setup" { python -m venv .venv; & $py -m pip install -q -r requirements.txt }
  "demo" { & $py demo.py }
  "test" { & $py -m pytest }
  "skills" { & $py skills\package.py }
}
exit $LASTEXITCODE
