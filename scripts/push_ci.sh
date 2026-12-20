#!/usr/bin/env bash
# 推送后强制检查远程 CI：失败即报错退出，不允许"只看本地 CI 就收工"
set -uo pipefail
cd "$(dirname "$0")/.."
for i in 1 2 3; do
  git -c http.version=HTTP/1.1 -c http.lowSpeedTime=60 push origin main && break
  echo "push 失败，$((i*10))s 后重试"; sleep 10
done
echo "== 等待 CI 启动"
sleep 20
for t in $(seq 1 40); do
  line=$(gh run list -L 1 2>/dev/null | head -1)
  status=$(echo "$line" | awk -F'\t' '{print $1}')
  if [ "$status" = "completed" ]; then
    concl=$(echo "$line" | awk -F'\t' '{print $2}')
    echo "$line"
    if [ "$concl" = "success" ]; then echo "CI OK"; exit 0; fi
    echo "CI FAILED — 查看：gh run view $(echo "$line" | awk -F'\t' '{print $7}') --log-failed"
    exit 1
  fi
  sleep 15
done
echo "CI 超时未完成，手动确认：gh run list -L 3"; exit 2
