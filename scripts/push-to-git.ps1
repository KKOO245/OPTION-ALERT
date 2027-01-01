# ============================================================
# OPTION-ALERT 一键推送（状态卡解读段重写 + analytics 日期口径修复）
# ------------------------------------------------------------
# 本次提交内容：
#   report\visual.py            状态卡解读段改为解释性叙述（正文无数字、规则合成；晚报无 0DTE 不再冒充）
#   src\storage.py              _today() 改用 America/Toronto；append_analytics 支持显式交易日
#   src\options_report.py       写入/读取 analytics 显式传 today_str（ET 交易日）
#   data\analytics\*.csv        历史晚报行日期回写 ET 交易日；重复晚报行去重（保留云端最终版）
#   tests\test_visual_report.py 解读段回归测试（晚报无 0DTE / 换月 / 事件窗口 / 正文无数字）
#   tests\test_storage_dates.py 日期口径回归测试（新增）
#   tests\run_all.py            登记新测试模块
#   outputs\visual\2026-12-31\  本地重新生成的 morning + 新增 evening HTML
#   scripts\push-to-git.ps1     本脚本
# 不包含（保持原样）：
#   thesis\chain_prune_report.* 今晚 19:00 归档清理 dry-run 写出
#   archive\                    归档 zip（未跟踪）
#
# 推送到 main 后，report/visual.py 的改动会自动触发 GitHub Pages
# “可视化报告 Pages” 工作流（约 1-2 分钟部署完成）。
#
# 用法：
#   powershell -ExecutionPolicy Bypass -File "C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT\scripts\push-to-git.ps1"
# 可选参数：
#   -Message "自定义提交信息"   -NoTests 跳过快速测试   -DryRun 只暂存并显示将提交内容，不提交不推送
# ============================================================
[CmdletBinding()]
param(
    [string]$Repo = "C:\Users\Kody\Documents\Codex\2026-08-17\xian\work\OPTION-ALERT",
    [string]$Message = "visual: 状态卡解读改为解释性叙述；修复 analytics 日期口径(ET)并回写历史",
    [string]$Python = "D:\git\python\python.exe",
    [switch]$NoTests,
    [switch]$DryRun
)
$ErrorActionPreference = "Stop"

$paths = @(
    "report/visual.py",
    "src/storage.py",
    "src/options_report.py",
    "tests/test_visual_report.py",
    "tests/test_storage_dates.py",
    "tests/run_all.py",
    "data/analytics",
    "outputs/visual/2026-12-31",
    "scripts/push-to-git.ps1"
)

if (-not (Test-Path -LiteralPath $Repo)) { throw "仓库不存在: $Repo" }
Set-Location -LiteralPath $Repo

if (-not $NoTests) {
    Write-Host "[1/4] 运行快速回归测试（visual + storage_dates）..."
    if (-not (Test-Path -LiteralPath $Python)) { throw "找不到 Python: $Python" }
    $code = @'
import sys
sys.path[:0] = ["tests", "."]
import test_visual_report as a, test_storage_dates as b
cnt = 0
for m in (a, b):
    for k in sorted(dir(m)):
        if k.startswith("test_") and callable(getattr(m, k)):
            getattr(m, k)()
            cnt += 1
print("PASS %d 项" % cnt)
'@
    $tmpPy = Join-Path $env:TEMP "oa_quick_test.py"
    Set-Content -LiteralPath $tmpPy -Value $code -Encoding ASCII
    try {
        & $Python $tmpPy
        if ($LASTEXITCODE -ne 0) { throw "快速测试未通过，已中止推送" }
    } finally {
        Remove-Item -LiteralPath $tmpPy -ErrorAction SilentlyContinue
    }
} else {
    Write-Host "[1/4] 跳过测试（-NoTests）"
}

Write-Host "[2/4] 暂存改动（只暂存本次清单，不带入归档产物）..."
git add -- $paths
if ($LASTEXITCODE -ne 0) { throw "git add 失败" }

git diff --cached --quiet
$hasStaged = ($LASTEXITCODE -ne 0)

if ($DryRun) {
    Write-Host "--- git status --short ---"
    git status --short
    if ($hasStaged) {
        Write-Host "--- 已暂存统计 ---"
        git diff --cached --stat
    } else {
        Write-Host "  暂存区没有新的改动"
    }
    Write-Host "[DryRun] 未提交、未推送。"
    return
}

Write-Host "[3/4] 提交..."
if ($hasStaged) {
    git commit -m $Message
    if ($LASTEXITCODE -ne 0) { throw "git commit 失败" }
} else {
    Write-Host "  无新的待提交改动（继续检查是否有未推送的本地提交）"
}

Write-Host "[4/4] 拉取远端（rebase + autostash）并推送..."
# 工作区可能有未暂存的归档产物（如 thesis\chain_prune_report.*）：用 --autostash 暂存后再 rebase，
# 否则 git pull --rebase 会因 "You have unstaged changes" 直接失败。
$pushed = $false
for ($i = 1; $i -le 3; $i++) {
    git pull --rebase --autostash origin main
    if ($LASTEXITCODE -ne 0) {
        $gitDir = (git rev-parse --git-dir 2>$null)
        if ($LASTEXITCODE -eq 0 -and $gitDir) {
            $gitDir = "$gitDir".Trim()
            if ((Test-Path (Join-Path $gitDir "rebase-merge")) -or (Test-Path (Join-Path $gitDir "rebase-apply"))) {
                git rebase --abort
            }
        }
        throw "远端与本地的提交冲突，rebase 已中止，需要人工处理"
    }
    $pending = git rev-list --count "origin/main..HEAD"
    if ($LASTEXITCODE -eq 0 -and [int]$pending -eq 0) {
        Write-Host "本地与远端已一致，无需推送。"
        $pushed = $true
        break
    }
    git push
    if ($LASTEXITCODE -eq 0) {
        Write-Host "已推送。"
        $pushed = $true
        break
    }
    Write-Host "  第 $i 次 push 失败，3 秒后重试..."
    Start-Sleep -Seconds 3
}
if (-not $pushed) { throw "连续 3 次 push 失败，请检查网络与 GitHub 凭据" }

Write-Host "--- 最新提交 ---"
git log -1 --format="%h %ad %s" --date=iso
Write-Host "完成。report/visual.py 已变更，GitHub Pages 工作流会被触发，约 1-2 分钟后线上页面更新。"
