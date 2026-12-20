# 协作规则（对本仓库操作的所有 Agent 生效）

## 推送即验 CI（强制）

**每次 `git push` 之后必须检查远程 CI 结果，不允许只看本地 `ci_local.py` 就收工。**

- 本地 CI 只有 6 项（外链内链 / 样式术语 / 条目覆盖 / 跨页一致性 / 生产属性 / 生成物收敛），**不包含 `.github/workflows/ci.yml` 里的 E6 质量守门**；E6 失败（版本头缺失、C 级页无链接、点名表不足 3 行）只有远程才报。
- 推送统一用脚本，脚本会在 CI 完成后返回结论，失败时非 0 退出：

```bash
./scripts/push_ci.sh
```

- 手动方式：`git push` → `sleep 60` → `gh run list -L 1` → 失败则 `gh run view <run_id> --log-failed`。
- 失败必须就地修（补版本头 / 补「资料来源」并写成 `<url>` 或 `[文本](url)`），不要靠删 CI run 掩盖。

## 提交格式

`批次 NNN：<做了什么>（关键数字）`，一次交付一个批次，一次交齐，不挤牙膏。

## 预提交钩子

仓库 pre-commit 会跑 `ci_local.py`：若提示 `PENDING … 尚未 git add`，执行 `git add -A && git commit` 再提交一次即可（内容无需改动）。
