# Do-Not-Purchase（不要买 / 少买清单）

> 消费避坑清单：把有实锤风险的品牌、企业、代工厂按品类整理，**每条都必须能追到官方文书**（处罚决定书、抽检通告、召回公告）或央视 / 主流媒体调查，不写“听说”。

> 数字：**454 页**（✅ 完成 454｜🟡 0｜📄 0，100%）｜证据 **A 400 · B 50 · C 4**｜外链 **3833** 条，图片 **5** 张〔官方原文占比与明细以 [STATUS.md](STATUS.md) 为准〕
>
> 看板口径：`README` / `STATUS.md` / `ROADMAP.md` 三份在库、由 CI 校验；`QA-REVIEW.md` 是本机复核记录（`.gitignore` 排除，**CI 不校验**），引用数字一律以 `STATUS.md` 为准。

## 三步上手

1. **先看结论**：[verdict-card.md](Spec/09-reference/verdict-card.md) —— 一页纸结论卡，按“别买 / 慎买”两档；顶部竖版图卡一屏扫完。本仓库不出“可以买”推荐，挑款只写判别标准与验货步骤，不点名品牌 / 型号。
2. **按场景查**：[quick-lookup.md](Spec/09-reference/quick-lookup.md) —— 190 条场景速查（食品 / 服装童装 / 家电数码 / 化妆品日用 / 服务预付），每行一条最硬证据。
3. **要证据进具体页**：[catalog.md](Spec/09-reference/catalog.md) —— 全库逐页目录；每页给点名主体＋机关文号，能点开核。

## 目录（9 个编号目录；覆盖矩阵按 10 个消费域归集）

- [吃 · 01-food](Spec/01-food) —— 103 页：乳品、肉、禽蛋、水产、油、调味、腌菜、糕点、蜜饯、茶、酒、水、预制菜、罐头、果汁、碳酸饮料、功能饮料、植物蛋白饮料、宠物食品
- [穿 · 02-clothing](Spec/02-clothing) —— 33 页：耐克 / 李宁 / 优衣库 / H&M / 波司登 / 七匹狼、校服、童装、内衣、袜子、雨具、老人鞋、防晒衣、卫衣、衬衫、奥莱渠道
- [住 · 03-living](Spec/03-living) —— 94 页：大家电、厨电、水暖五金、家具、家纺、照明、门锁、电动车、取暖、汽车用品
- [行 · 04-travel](Spec/04-travel) —— 4 页：出行住宿、刹车油 / 冷却液（偏薄，欢迎补）
- [用 · 05-daily-use](Spec/05-daily-use) —— 63 页：日化、纸品、3C 配件、箱包、劳保防护、宠物用品、孕产用品
- [儿童 · 06-kids](Spec/06-kids) —— 33 页：安全座椅 / 推车 / 婴儿床 / 玩具 / 文具 / 保温杯 / 湿巾 / 鞋 / 学习桌灯
- [服务 · 07-services](Spec/07-services) —— 33 页：预付跑路、教培闭店、美容美发、家政、租车 / 代驾、婚庆、驾校、殡葬、贷款中介、医美口腔月子
- [原则抵制 · 08-boycott](Spec/08-boycott) —— 4 页：传销 / 诈骗、用工歧视、人设冲突等原则性问题
- [信息校准 · 09-reference](Spec/09-reference) —— 87 页：结论卡、场景速查、全库目录、各地通告、平台问题、证据台账、配料表词表与标准矩阵
- [品牌总表 · BRANDS.md](BRANDS.md) —— 跨文件汇总的全部风险品牌名，按“不要买 / 少买 / 附”分组

## 证据规则

- 分级只统计「资料来源」章节内的链接；正文点名、"出事找谁"里的查询入口 / 检索栏目不计分级。
- **A**：资料来源含 ≥2 条官方原始文书链接（gov.cn / 总局 / 召回中心 / 海外监管 / EUR-Lex、eCFR、Federal Register、Codex 官方文本）。
- **B**：资料来源含 1 条官方文书，或央视、央广、新华社、人民网、光明网等权威媒体调查。
- **C**：资料来源仅有自媒体 / 短视频转载或无外链（数量见顶部数字行，主要为索引页与台账）。
- **线索串**：页内标注“（转载摘要，无官方原文链接，仅作线索）”的条目，**无官方原文，仅作线索**，不能当结论引用。
- **不计证据分**：企查查 / 天眼查 / 启信宝等工商数据站、品牌官网、企业 IR / 投资者关系页面，既不算官方文书也不算权威媒体，不参与 A/B/C 分级。

## CI（自动校验）

推送和 PR 都会跑 [`.github/workflows/ci.yml`](.github/workflows/ci.yml)，Python 3.11，共 **13 个校验步骤**（下面按类归成 10 条，第 10 条不阻断），任一失败即红：

1. `scripts/check_links.py`：全库 `.md` 的相对内链与相对图片必须指向真实文件，死链 0；
2. `scripts/status.py` 重算 `STATUS.md`，提交里的 `STATUS.md` 必须与重算结果一字不差（防止看板过期）；
3. 页数覆盖断言：`STATUS.md` 的总页数等于 `Spec/**/*.md` 实际文件数，且全部 ✅ 完成、🟡/📄 为 0、完成率 100%；
4. `scripts/sync_numbers.py --check`：`README` / `ROADMAP` / `quick-lookup` / `coverage-matrix` / `backlog` 里的页数、A·B·C、外链、速查条数必须等于仓库现状，手改即红；
5. `scripts/check_style.py` ＋ 质量守门（E6）：每页必须有版本头（`> 版本：v…｜状态：…`）；A 级页「资料来源」≥2 条链且 ≥1 条官方域；含「点名单」章节的页表格 ≥3 行数据；全库不得出现正面推荐字样；`catalog.md` 必须覆盖全部页面、章节序号连续；
6. `scripts/check_item_coverage.py`：23 期通报页的**条目编号不重复、不跳号**，「条数」加总与编号个数对得上，「不合格批次」多于条数时页内必须写明「含 N 批」——防止同一条被写进两个簇、或某条压根没进任何簇而总数照样凑对。（05／81／92 三期仍是纯簇级结构、无编号列，脚本只提示不报错。）
7. `scripts/gen_cities.py --check`：27 个省级页与总览的统计必须与 `data/cities-2026.csv`（333 行单一数据源）一致；
8. `scripts/gen_cite_index.py --check`：每篇期页的「品类页里的落点」必须与品类页当下的引用一致。品类页加一行、改一处期号，这节就过期，CI 会红——防止反向索引变成摆设；
9. 仓库内不得出现 `.pem / .key / .p12 / id_rsa / .env / secrets.*` 等疑似密钥文件；`STATUS.md` 不得有空的日期列；
10. `scripts/check_external.py --sample 100`：外链可达性抽样，**只记录不阻断**（公网波动不该染红提交），真死链由每周一的 `link-audit.yml` 兜底。

本地复跑同一套校验（一条命令，在仓库根目录）：

```bash
python3 scripts/ci_local.py     # 顺序由脚本负责，生成物自动回写并收敛到稳定
# 返回 2 表示「生成物已回写、还没 git add」，照提示重新 commit 即可
```

一次性装钩子（之后每次 `git commit` 自动跑上面这条，红就提交不了；应急用 `SKIP_CI=1 git commit`）：

```bash
git config core.hooksPath .githooks
```

逐条手跑等价于（CI 里就是这么排的，**顺序不能颠倒**）：

```bash
python3 scripts/check_links.py && python3 scripts/status.py && git diff --exit-code -- STATUS.md && python3 scripts/check_style.py && python3 scripts/check_item_coverage.py && python3 scripts/gen_cite_index.py --check && python3 scripts/sync_numbers.py --check && python3 scripts/gen_cities.py --check && echo "CI OK"
```

外链可达性为可选抽样检查，不进默认 CI 门禁（避免公网波动染红）：`python3 scripts/check_external.py --sample 120`（`--strict` 才按不可达判失败）。

## 怎么贡献

1. **提单要带官方文书链接**：处罚决定书、抽检通告、召回公告原件（机关＋文号），或央视 / 主流媒体调查原文。
2. **不接受“听说”**：无文书、只有截图与转述的，标为“线索”进 `Spec/09-reference/evidence-backlog.md`，不写进正文页。
3. **跑一遍 CI**：改完跑 `python3 scripts/status.py` 刷新看板，本地复跑命令须输出 `CI OK`，再提交；细则见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可

内容以 [CC BY 4.0](LICENSE) 授权：可转载与改编，须署名并注明来源页链接。
