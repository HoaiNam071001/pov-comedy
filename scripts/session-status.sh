#!/bin/sh
# In trạng thái dự án đầu mỗi session (hook SessionStart của Claude Code): bảng giai đoạn + số việc chờ thử tay.
ROOT="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"
echo "## Trạng thái hiện tại (docs/02-lo-trinh.md)"
awk '/^\| GĐ \|/{on=1} on&&/^\|/{print} on&&!/^\|/{exit}' "$ROOT/docs/02-lo-trinh.md"
PENDING=$(grep -c '^- \[ \]' "$ROOT/docs/tasks/checks.md" 2>/dev/null || echo 0)
echo
echo "Việc chờ người dùng thử tay: $PENDING (docs/tasks/checks.md)"
