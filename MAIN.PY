@'
.venv/
.env
__pycache__/
'@ | Set-Content -Path .gitignore -Encoding UTF8

@'
OPENAI_API_KEY=your-gemini-api-key
OPENAI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
AGENT_MODEL=gemini-3-flash-preview
'@ | Set-Content -Path .env.example -Encoding UTF8

@'
if (Test-Path .\.venv\Scripts\Activate.ps1) { . .\.venv\Scripts\Activate.ps1 }
if (Test-Path .\.env) {
    Get-Content .\.env | ForEach-Object {
        if ($_ -match '^\s*([^#][^=]+)=(.*)$') {
            [Environment]::SetEnvironmentVariable($matches[1].Trim(), $matches[2].Trim().Trim('"'), "Process")
        }
    }
}
if (-not $env:OPENAI_BASE_URL) { $env:OPENAI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/" }
if (-not $env:AGENT_MODEL) { $env:AGENT_MODEL = "gemini-3-flash-preview" }
python agent.py
'@ | Set-Content -Path run.ps1 -Encoding UTF8
