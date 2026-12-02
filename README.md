# Do-Not-Purchase（不要买 / 少买清单）

> 消费避坑清单：把有实锤风险的品牌、企业、代工厂按品类整理，**每条都必须能追到官方文书**（处罚决定书、抽检通告、召回公告）或央视 / 主流媒体调查，不写“听说”。

> 数字：**290 页**（✅ 完成 290｜🟡 0｜📄 0，100%）｜证据 **A 249 · B 36 · C 5**｜外链 **2385** 条，官方原文 **1466** 条（**61.5%**）｜短视频 / 自媒体转载 11 条〔以 [STATUS.md](STATUS.md) 为准〕

## 三步上手

1. **先看结论**：[verdict-card.md](Spec/09-reference/verdict-card.md) —— 29 条结论卡，别买 15 / 慎买 10 / 可以买 4，顶部 3 张竖版图卡一屏扫完。
2. **按场景查**：[quick-lookup.md](Spec/09-reference/quick-lookup.md) —— 49 条场景速查（食品 / 服装童装 / 家电数码 / 化妆品日用 / 服务预付），每行一条最硬证据。
3. **要证据进具体页**：[catalog.md](Spec/09-reference/catalog.md) —— 全库逐页目录；每页给点名主体＋机关文号，能点开核。

## 目录（10 个消费域）

- [吃 · 01-food](Spec/01-food) —— 38 页：乳品、肉、油、调味、腌菜、糕点、蜜饯、茶、酒、水、预制菜、宠物食品
- [穿 · 02-clothing](Spec/02-clothing) —— 15 页：耐克 / 李宁 / 优衣库 / H&M / 波司登 / 七匹狼、校服、童装、内衣、袜子、雨具、老人鞋
- [住 · 03-living](Spec/03-living) —— 88 页：大家电、厨电、水暖五金、家具、家纺、照明、门锁、电动车、取暖、汽车用品
- [行 · 04-travel](Spec/04-travel) —— 3 页：出行住宿、刹车油 / 冷却液（偏薄，欢迎补）
- [用 · 05-daily-use](Spec/05-daily-use) —— 50 页：日化、纸品、3C 配件、箱包、劳保防护、宠物用品、孕产用品
- [儿童 · 06-kids](Spec/06-kids) —— 34 页：安全座椅 / 推车 / 婴儿床 / 玩具 / 文具 / 保温杯 / 湿巾 / 鞋 / 学习桌灯
- [服务 · 07-services](Spec/07-services) —— 33 页：预付跑路、教培闭店、美容美发、家政、租车 / 代驾、婚庆、驾校、殡葬、贷款中介、医美口腔月子
- [原则抵制 · 08-boycott](Spec/08-boycott) —— 4 页：传销 / 诈骗、用工歧视、人设冲突等原则性问题
- [信息校准 · 09-reference](Spec/09-reference) —— 22 页：结论卡、场景速查、全库目录、各地通告、平台问题、证据台账、配料表词表与标准矩阵
- [品牌总表 · BRANDS.md](BRANDS.md) —— 跨文件汇总的全部风险品牌名，按“不要买 / 少买 / 附”分组

## 证据规则

- **A**：本页含 ≥2 条官方原始文书链接（gov.cn / 总局 / 召回中心 / 海外监管 / EUR-Lex、eCFR、Federal Register、Codex 官方文本）。
- **B**：1 条官方文书，或央视、央广、新华社、人民网、光明网等权威媒体调查。
- **C**：仅有自媒体 / 短视频转载或无外链（现存 5 页，均为索引页）。
- **线索串**：页内标注“（转载摘要，无官方原文链接，仅作线索）”的条目，**无官方原文，仅作线索**，不能当结论引用。

## CI（自动校验）

推送和 PR 都会跑 [`.github/workflows/ci.yml`](.github/workflows/ci.yml)，Python 3.11，检查四项，任一失败即红：

1. `scripts/check_links.py`：全库 `.md` 的相对内链与相对图片必须指向真实文件，死链 0；
2. `scripts/status.py` 重算 `STATUS.md`，提交里的 `STATUS.md` 必须与重算结果一字不差（防止看板过期）；
3. 页数覆盖断言：`STATUS.md` 的总页数等于 `Spec/**/*.md` 实际文件数，且全部 ✅ 完成、🟡/📄 为 0、完成率 100%；
4. 仓库内不得出现 `.pem / .key / .p12 / id_rsa / .env / secrets.*` 等疑似密钥文件。

本地复跑同一套校验（一条命令，在仓库根目录）：

```bash
python3 scripts/check_links.py && python3 scripts/status.py && git diff --exit-code -- STATUS.md && echo "CI OK"
```

## 怎么贡献

1. **提单要带官方文书链接**：处罚决定书、抽检通告、召回公告原件（机关＋文号），或央视 / 主流媒体调查原文。
2. **不接受“听说”**：无文书、只有截图与转述的，标为“线索”进 `Spec/09-reference/evidence-backlog.md`，不写进正文页。
3. **跑一遍 CI**：改完跑 `python3 scripts/status.py` 刷新看板，本地复跑命令须输出 `CI OK`，再提交；细则见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可

内容以 [CC BY 4.0](LICENSE) 授权：可转载与改编，须署名并注明来源页链接。
