#!/bin/zsh
set -u

SCRIPT_PATH="$0"
if [[ "$SCRIPT_PATH" != /* ]]; then
  SCRIPT_PATH="$PWD/$SCRIPT_PATH"
fi

ROOT_DIR="$(cd "$(dirname "$SCRIPT_PATH")" && pwd)"
cd "$ROOT_DIR" || exit 1

echo "抖店运营智能体启动器"
echo "项目目录：$ROOT_DIR"
echo
export PORT="${PORT:-8010}"
export AUTO_PORT="${AUTO_PORT:-1}"
echo "启动成功后，请在浏览器打开终端里 API 后面的地址。"
echo "默认从 http://127.0.0.1:$PORT/ 启动；如端口被占，会自动尝试下一个端口。"
echo
echo "停止服务：回到这个终端窗口按 Ctrl+C"
echo

if [ ! -x "$ROOT_DIR/start.sh" ]; then
  echo "启动失败：start.sh 不存在或不可执行。"
  echo "请在终端执行：chmod +x start.sh"
  echo
  echo "按任意键关闭..."
  read -k 1 -s _
  exit 1
fi

"$ROOT_DIR/start.sh"
STATUS=$?

echo
if [ "$STATUS" -eq 0 ]; then
  echo "服务已退出。"
else
  echo "服务启动失败或已退出，退出码：$STATUS"
fi
echo
echo "按任意键关闭..."
read -k 1 -s _
