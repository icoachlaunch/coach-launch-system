# build_from_core.ps1 - builds BOTH editions of an asset from ONE shared core, so the method is written once.
#   member edition (Guidebook prompt) = modules\<pillar>\<module>\member-shell.md + core.md -> <module>-prompt.md
#   agency edition (operator skill)   = CLIENT ENGINE\skills\<skill>\operator-shell.md + core.md -> SKILL.md
# Edit core.md or a shell, never the built files. Then:
#   powershell -ExecutionPolicy Bypass -File scripts\build_from_core.ps1 -Module event-magnet
#   powershell -ExecutionPolicy Bypass -File scripts\build_guidebook.ps1 -Apply          (re-embed the Guidebook page)
#   powershell -ExecutionPolicy Bypass -File "..\..\skills\_dist\build-dist.ps1" -Only <skill>   (new agency zip)
param([Parameter(Mandatory)][string]$Module)
$ErrorActionPreference = 'Stop'
$enc  = [Text.UTF8Encoding]::new($false)
$root = Split-Path -Parent $PSScriptRoot                       # ...\cl-engine-builder-prompts
$skills = Join-Path (Split-Path -Parent (Split-Path -Parent $root)) 'skills'
$map = @{ 'event-magnet'      = @{ dir = 'modules\1-offer-matrix\event-magnet';      skill = 'cl-event-magnet-builder' }
          'genie-x-converter' = @{ dir = 'modules\2-money-magnet\genie-x-converter'; skill = 'cl-geniex-event-emails' } }
if (-not $map.ContainsKey($Module)) { throw "No core set up for '$Module'. Add it to `$map." }
$mdir = Join-Path $root $map[$Module].dir
$sdir = Join-Path $skills $map[$Module].skill
function Read([string]$p) { if (-not (Test-Path -LiteralPath $p)) { throw "Missing $p" }; ([IO.File]::ReadAllText($p, $enc) -replace "`r`n", "`n") }
$core   = Read (Join-Path $mdir 'core.md')
$member = Read (Join-Path $mdir 'member-shell.md')
$oper   = Read (Join-Path $sdir 'operator-shell.md')
$i = $core.IndexOf('-->'); if ($i -lt 0) { throw 'core.md must open with its header comment' }
$body = $core.Substring($i + 3).TrimStart("`n")
$banner = "<!-- BUILT FILE: made from member-shell.md + core.md by scripts\build_from_core.ps1. Edit those, not this. -->`n`n"
$prompt = $banner + $member.TrimEnd() + "`n`n" + $body
$skill  = $oper.TrimEnd() + "`n`n" + $body
if (-not $skill.StartsWith("---`nname:")) { throw 'operator-shell.md must start with the skill frontmatter' }
[IO.File]::WriteAllText((Join-Path $mdir "$Module-prompt.md"), $prompt, $enc)
[IO.File]::WriteAllText((Join-Path $sdir 'SKILL.md'), $skill, $enc)
'{0,-28} {1,6} lines' -f "member: $Module-prompt.md", ($prompt -split "`n").Count
'{0,-28} {1,6} lines' -f "agency: $($map[$Module].skill)\SKILL.md", ($skill -split "`n").Count
'{0,-28} {1,6} lines (shared)' -f 'core.md', ($body -split "`n").Count
