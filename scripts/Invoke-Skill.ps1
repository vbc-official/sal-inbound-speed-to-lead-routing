<#
.SYNOPSIS
PowerShell runner for standalone skill repository sal-inbound-speed-to-lead-routing.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sal-inbound-speed-to-lead-routing'
)

$ErrorActionPreference = 'Stop'
$SkillId = '361'
$SkillSlug = 'sal-inbound-speed-to-lead-routing'
$RepoUrl = 'https://github.com/vbc-official/sal-inbound-speed-to-lead-routing.git'

$RequiredInputs = @(
    @{ Field = 'Inbound Lead Sources'; Detail = 'Demo request forms, pricing inquiries, chat widgets, and event scans.' },
    @{ Field = 'Territory & Segment Rules'; Detail = 'Account ownership, employee-size bands, named-account lists, and round-robin pools.' },
    @{ Field = 'Enrichment & Scoring Tools'; Detail = 'Clearbit/ZoomInfo/Apollo APIs or CRM matching logic for instant firmographics.' },
    @{ Field = 'SLA & Escalation Targets'; Detail = 'Response time targets by tier (e.g., <5 min for Tier 1/2, automated nurture for Tier 3).' }
)
$Checklist = @(
    'Inbound routing flowchart covering existing customers, open opps, named accounts, and round-robin.',
    'Minimalist form specification + real-time enrichment field mapping.',
    'Instant calendar booking and 5-minute/10-minute escalation alert configuration.',
    'Weekly inbound funnel dashboard (Submissions -> Booked -> Held -> Qualified).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Sub-5-Minute Inbound Speed-to-Lead Routing and Qualification'
            Category = 'Sales, CRM & Customer Success'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
