# 全局进度看板

> 自动生成：`python3 scripts/status.py`。共 **475** 页：✅ 完成 **475**｜🟡 部分点名 **0**｜📄 骨架 **0**，完成率 **100%**。
> 版本规则：v0.1 骨架（无点名）→ v0.5 部分点名（≥1 主体）→ v1.0 完成（≥3 主体＋官方来源）→ 每轮 +0.1。
> 当前阶段：**E**（E1 发布闭环 → E2 证据存量分级 → E3 覆盖矩阵＋补页 → E4 月度官方 feed → E5 可读性 → E6 质量守门）；阶段 A–D 已收尾，设计见 `ROADMAP.md` v2.0。

## 一、按分类统计

| 分类 | 总页 | ✅ 完成 | 🟡 部分 | 📄 骨架 | 完成率 |
| ---- | ---: | ---: | ---: | ---: | ---: |
| 食品 / 入口（`01-food`） | 108 | 108 | 0 | 0 | 100% |
| 服装（`02-clothing`） | 33 | 33 | 0 | 0 | 100% |
| 居家 / 家电 / 出行硬件（`03-living`） | 96 | 96 | 0 | 0 | 100% |
| 出行（`04-travel`） | 5 | 5 | 0 | 0 | 100% |
| 日化 / 日用（`05-daily-use`） | 68 | 68 | 0 | 0 | 100% |
| 儿童（`06-kids`） | 33 | 33 | 0 | 0 | 100% |
| 服务 / 预付（`07-services`） | 35 | 35 | 0 | 0 | 100% |
| 抵制类（`08-boycott`） | 4 | 4 | 0 | 0 | 100% |
| 方法与索引（`09-reference`） | 93 | 93 | 0 | 0 | 100% |
| **合计** | **475** | **475** | **0** | **0** | **100%** |

## 二、证据质量看板

> 定义：分级只统计「资料来源」章节内链接——**A** = 来源节含 ≥2 条官方原始文书链接（gov.cn / 总局 / 召回中心 / 海外监管）；**B** = 1 条官方或权威媒体（央视、央广、新华社、人民网、光明网）；**C** = 仅有自媒体/短视频转载或无外链。官方原文域含欧盟 EUR-Lex、美国 eCFR/Federal Register、Codex 官方文本域（codex.fao.org / codexalimentarius.org），另含国家标准全文公开系统（openstd/std.samr）。

| 证据等级 | 页数 | 占比 | 含义 |
| ---- | ---: | ---: | ---- |
| A | 418 | 88% | 可直接引用原始文书 |
| B | 53 | 11% | 权威媒体转述，可作依据 |
| C | 4 | 1% | 需补官方文书（下一阶段 P0） |
| **合计** | **475** | **100%** | — |

- 分级以**页**为单位：A 级只表示该页「资料来源」节有 ≥2 条官方原文，**不代表点名表每一行都有文书**——`08-boycott` 的用工歧视 / 价值观类条目多以媒体调查为据，按行引用前须回到原链核对。
- 全库外链 **4942** 条；官方原始链接 **3751** 条；自媒体/短视频转载链接 **53** 条。
- 仍含转载来源的页面 **37** 页，清单见 `README.md` 末尾说明；优先处理清单：

  - `Spec/01-food/biscuit.md`
  - `Spec/01-food/canned-food.md`
  - `Spec/01-food/condiment.md`
  - `Spec/01-food/cotti.md`
  - `Spec/01-food/dairy-guide.md`
  - `Spec/01-food/ham-sausage.md`
  - `Spec/01-food/lemon-water.md`
  - `Spec/01-food/luckin.md`
  - `Spec/01-food/mixue.md`
  - `Spec/02-clothing/chinese-style.md`
  - `Spec/02-clothing/hosiery-leggings.md`
  - `Spec/02-clothing/knitwear.md`
  - 其余 25 页见 `Spec/09-reference/backlog.md` 阶段 A 清单

### 行级引用覆盖率（启发式，不参与分级）

> 口径：以「点名」小节表格的**数据行**为单位，看行内有没有写清出处——**强锚点**＝文号（`〔2026〕N 号`）/ 期号 / 决定书・判决・裁定 / 官方域链接；**文书用语**＝通报、通告、公告、公示、召回、处罚、责令、立案、核查处置、风险监测、抽检、检验。两者都不带的行走「只写了事实、出处留在本页资料来源节」，引用前须回来源节核对。**本节只用来定位行内引用最薄的页，不改变 A/B/C 分级**（分级仍只看「资料来源」节）。

| 目录 | 点名行 | 强锚点 | 至少含文书用语 |
| ---- | ---: | ---: | ---: |
| `01-food` | 1025 | 590（58%） | 438（43%） |
| `02-clothing` | 213 | 7（3%） | 57（27%） |
| `03-living` | 617 | 42（7%） | 223（36%） |
| `04-travel` | 41 | 1（2%） | 9（22%） |
| `05-daily-use` | 584 | 51（9%） | 246（42%） |
| `06-kids` | 341 | 5（1%） | 122（36%） |
| `07-services` | 160 | 50（31%） | 81（51%） |
| `09-reference` | 184 | 9（5%） | 37（20%） |
| **合计** | **3165** | **755（24%）** | **1213（38%）** |

- 全库点名行 **3165** 条：行内带强锚点 **755** 条、带文书用语 **1213** 条；其余行靠本页来源节回溯。
- 行内引用缺口最大的 6 页（≥6 行、不含索引目录，按无锚点行数降序），补文号优先从这里挑：

  - `Spec/06-kids/toys.md`（57 行，其中 57 行无强锚点）
  - `Spec/06-kids/kids-clothing.md`（51 行，其中 51 行无强锚点）
  - `Spec/02-clothing/rainwear.md`（37 行，其中 37 行无强锚点）
  - `Spec/05-daily-use/toothbrush.md`（25 行，其中 25 行无强锚点）
  - `Spec/05-daily-use/swimwear.md`（25 行，其中 25 行无强锚点）
  - `Spec/03-living/bedding.md`（25 行，其中 25 行无强锚点）

## 三、证据存量分级

> 口径：**线索** = 页内标注“（转载摘要，无官方原文链接，仅作线索）”的条目；按关键词与“文号/期号 / 机关 / 试过入口”字段特征自动归类——**S1** 媒体自购送检与实测、**S2** 消委会・消保委比较试验、**S3** 官方文书未上网或检索不可达、**S5** 企业声明与个案舆情、**S9** 解读 / 科普 / 方法学等无法归入前四类者。

| 档 | 含义 | 条数 | 涉及页 | 处置 |
| ---- | ---- | ---: | ---: | ---- |
| S1 | 媒体自购送检 / 实测 | 7 | 7 | 永久保留档（无机关文书，不做点名依据） |
| S2 | 消委会・消保委比较试验 | 8 | 7 | 永久保留档（机构比较试验，非行政文书） |
| S3 | 官方文书未上网 / 检索不可达 | 16 | 15 | 可升级存量：进 `Spec/09-reference/evidence-backlog.md` 逐条取证 |
| S5 | 企业声明 / 个案舆情 | 12 | 10 | 永久保留档（企业单方 / 消费者个案） |
| S9 | 未分类（解读 / 科普 / 方法学） | 14 | 12 | 永久保留档（方法学与解读类） |
| **合计** | 线索总数 | **57** | — | — |

- **可升级存量（S3）**：**16** 条 —— 其中**需登录态可升级 6** 条、**已封死 15** 条（KPI 线：需登录态 ≤10，当前 6）。逐条机关、文号、已试入口与结论见 `Spec/09-reference/evidence-backlog.md`。
- **永久保留量（S1＋S2＋S5＋S9）**：**41** 条（S1 7 / S2 8 / S5 12 / S9 14）——这些档位不产机关文书，永久作线索保留，不参与点名。
- 线索总数 **57** 条 ＝ 各档之和，随页面增删自动重算。
- 本节是 S1–S9 各档条数的**唯一出处**；`backlog.md`、`ROADMAP.md` 等处只引用本节，不另存数字。

## 四、P0 / P1 任务完成情况

| 优先级 | 专题 | 页面 | 状态 | 版本 | 更新 |
| ---- | ---- | ---- | ---- | ---- | ---- |
| P0 | 儿童安全座椅 | [safety-seat.md](Spec/06-kids/safety-seat.md) | ✅ | v1.0 | 2026-11-30 |
| P0 | 婴儿推车 | [stroller.md](Spec/06-kids/stroller.md) | ✅ | v1.1 | 2026-11-30 |
| P0 | 儿童玩具 | [toys.md](Spec/06-kids/toys.md) | ✅ | v1.5 | 2026-11-30 |
| P0 | 婴儿纸尿裤 | [diapers.md](Spec/06-kids/diapers.md) | ✅ | v0.9 | 2026-11-30 |
| P0 | 学生文具/书包/书皮 | [school-supplies.md](Spec/06-kids/school-supplies.md) | ✅ | v1.3 | 2026-12-17 |
| P0 | 护眼台灯 | [study-lamp.md](Spec/06-kids/study-lamp.md) | ✅ | v1.1 | 2026-12-10 |
| P0 | 充电宝/锂电池 | [power-bank.md](Spec/05-daily-use/power-bank.md) | ✅ | v1.3 | 2026-12-17 |
| P0 | 燃气灶/热水器 | `Spec/03-living/gas-appliance.md` | ❌ 未建 | — | — |
| P0 | 家用净水器 | [water-purifier.md](Spec/03-living/water-purifier.md) | ✅ | v1.2 | 2026-12-18 |
| P0 | 保健品 | [supplements.md](Spec/01-food/supplements.md) | ✅ | v2.4 | 2026-12-19 |
| P0 | 宠物食品 | [pet-food.md](Spec/01-food/pet-food.md) | ✅ | v1.2 | 2026-12-08 |
| P1 | 食用油 | [cooking-oil.md](Spec/01-food/cooking-oil.md) | ✅ | v1.21 | 2026-12-20 |
| P1 | 大米 | [rice.md](Spec/01-food/rice.md) | ✅ | v1.7 | 2026-12-19 |
| P1 | 酱油 | [soy-sauce.md](Spec/01-food/soy-sauce.md) | ✅ | v1.19 | 2026-12-20 |
| P1 | 蜂蜜 | [honey.md](Spec/01-food/honey.md) | ✅ | v1.17 | 2026-12-20 |
| P1 | 月饼粽子包装 | [mooncake-packaging.md](Spec/01-food/mooncake-packaging.md) | ✅ | v1.1 | 2026-12-08 |
| P1 | 空气炸锅 | [air-fryer.md](Spec/03-living/air-fryer.md) | ✅ | v1.1 | 2026-11-30 |
| P1 | 电饭煲/压力锅 | [rice-cooker.md](Spec/03-living/rice-cooker.md) | ✅ | v1.2 | 2026-12-18 |
| P1 | 取暖器 | [heater.md](Spec/03-living/heater.md) | ✅ | v1.3 | 2026-12-17 |
| P1 | 加湿器 | [humidifier.md](Spec/03-living/humidifier.md) | ✅ | v1.5 | 2026-12-18 |
| P1 | 洗手液/消毒液 | [hand-wash.md](Spec/05-daily-use/hand-wash.md) | ✅ | v1.2 | 2026-12-17 |
| P1 | 防晒霜 | [sunscreen.md](Spec/05-daily-use/sunscreen.md) | ✅ | v1.2 | 2026-12-10 |
| P1 | 面膜 | [mask.md](Spec/05-daily-use/mask.md) | ✅ | v1.2 | 2026-12-14 |
| P1 | 儿童牙膏 | [kids-toothpaste.md](Spec/05-daily-use/kids-toothpaste.md) | ✅ | v1.1 | 2026-12-11 |
| P1 | 头盔 | [helmet.md](Spec/03-living/helmet.md) | ✅ | v1.0 | 2026-11-30 |
| P1 | 儿童泳圈 | [swim-ring.md](Spec/03-living/swim-ring.md) | ✅ | v1.1 | 2026-12-11 |
| P1 | 滑板车/平衡车 | [scooter.md](Spec/03-living/scooter.md) | ✅ | v1.0 | 2026-11-30 |
| P1 | 板材/涂料 | [board-paint.md](Spec/03-living/board-paint.md) | ✅ | v1.0 | 2026-11-30 |
| P1 | 床垫 | [mattress.md](Spec/03-living/mattress.md) | ✅ | v1.1 | 2026-12-10 |
| P1 | 瓷砖/石材 | [tile.md](Spec/03-living/tile.md) | ✅ | v1.0 | 2026-11-30 |
| P1 | 智能门锁 | [smart-lock.md](Spec/03-living/smart-lock.md) | ✅ | v1.1 | 2026-11-30 |

## 五、全部页面明细

### 食品 / 入口（`01-food`）

| 页面 | 状态 | 版本 | 最近更新 |
| ---- | ---- | ---- | ---- |
| [additive-gap.md](Spec/01-food/additive-gap.md) | ✅ | v1.6 | 2026-12-19 |
| [bakery.md](Spec/01-food/bakery.md) | ✅ | v3.21 | 2026-12-20 |
| [bean-paste.md](Spec/01-food/bean-paste.md) | ✅ | v1.0 | 2026-12-10 |
| [beef.md](Spec/01-food/beef.md) | ✅ | v1.19 | 2026-12-20 |
| [beer.md](Spec/01-food/beer.md) | ✅ | v1.0 | 2026-12-28 |
| [beverage-index.md](Spec/01-food/beverage-index.md) | ✅ | v1.1 | 2026-12-19 |
| [biscuit.md](Spec/01-food/biscuit.md) | ✅ | v1.8 | 2026-12-19 |
| [boiled-fish.md](Spec/01-food/boiled-fish.md) | ✅ | v1.0 | 2026-12-08 |
| [bottled-tea.md](Spec/01-food/bottled-tea.md) | ✅ | v1.1 | 2026-12-17 |
| [braised-deli.md](Spec/01-food/braised-deli.md) | ✅ | v1.21 | 2026-12-20 |
| [candy.md](Spec/01-food/candy.md) | ✅ | v1.13 | 2026-12-19 |
| [canned-food.md](Spec/01-food/canned-food.md) | ✅ | v1.8 | 2026-12-19 |
| [carbonated-drinks.md](Spec/01-food/carbonated-drinks.md) | ✅ | v1.8 | 2026-12-19 |
| [cereal-flour.md](Spec/01-food/cereal-flour.md) | ✅ | v1.15 | 2026-12-20 |
| [chicken-essence.md](Spec/01-food/chicken-essence.md) | ✅ | v1.0 | 2026-12-10 |
| [coconut-water.md](Spec/01-food/coconut-water.md) | ✅ | v1.2 | 2026-12-19 |
| [coffee-drinks.md](Spec/01-food/coffee-drinks.md) | ✅ | v1.1 | 2026-12-19 |
| [coffee.md](Spec/01-food/coffee.md) | ✅ | v2.2 | 2026-12-08 |
| [cold-noodles.md](Spec/01-food/cold-noodles.md) | ✅ | v1.5 | 2026-12-20 |
| [colorants.md](Spec/01-food/colorants.md) | ✅ | v1.0 | 2026-12-16 |
| [condiment.md](Spec/01-food/condiment.md) | ✅ | v1.31 | 2026-12-20 |
| [cooking-oil.md](Spec/01-food/cooking-oil.md) | ✅ | v1.21 | 2026-12-20 |
| [cooking-wine.md](Spec/01-food/cooking-wine.md) | ✅ | v1.3 | 2026-12-19 |
| [cotti.md](Spec/01-food/cotti.md) | ✅ | v1.1 | 2026-12-08 |
| [cured-meat.md](Spec/01-food/cured-meat.md) | ✅ | v1.19 | 2026-12-20 |
| [dairy-drinks.md](Spec/01-food/dairy-drinks.md) | ✅ | v1.1 | 2026-12-19 |
| [dairy-guide.md](Spec/01-food/dairy-guide.md) | ✅ | v1.8 | 2026-12-19 |
| [dried-fruit.md](Spec/01-food/dried-fruit.md) | ✅ | v3.15 | 2026-12-19 |
| [dried-noodles.md](Spec/01-food/dried-noodles.md) | ✅ | v1.1 | 2026-12-10 |
| [dried-seafood.md](Spec/01-food/dried-seafood.md) | ✅ | v1.4 | 2026-12-19 |
| [dried-vegetables.md](Spec/01-food/dried-vegetables.md) | ✅ | v1.23 | 2026-12-19 |
| [eggs.md](Spec/01-food/eggs.md) | ✅ | v1.14 | 2026-12-20 |
| [energy-drinks.md](Spec/01-food/energy-drinks.md) | ✅ | v1.3 | 2026-12-08 |
| [fish.md](Spec/01-food/fish.md) | ✅ | v1.31 | 2026-12-20 |
| [flour-noodles.md](Spec/01-food/flour-noodles.md) | ✅ | v1.21 | 2026-12-20 |
| [food-safety.md](Spec/01-food/food-safety.md) | ✅ | v1.2 | 2026-12-08 |
| [frozen-food.md](Spec/01-food/frozen-food.md) | ✅ | v1.11 | 2026-12-19 |
| [fruits.md](Spec/01-food/fruits.md) | ✅ | v2.32 | 2026-12-20 |
| [fsmp.md](Spec/01-food/fsmp.md) | ✅ | v1.4 | 2026-12-20 |
| [grilled-fish.md](Spec/01-food/grilled-fish.md) | ✅ | v1.0 | 2026-12-08 |
| [ham-sausage.md](Spec/01-food/ham-sausage.md) | ✅ | v1.13 | 2026-12-19 |
| [hema.md](Spec/01-food/hema.md) | ✅ | v1.1 | 2026-12-08 |
| [herbal-tea.md](Spec/01-food/herbal-tea.md) | ✅ | v1.1 | 2026-12-10 |
| [high-calorie.md](Spec/01-food/high-calorie.md) | ✅ | v1.1 | 2026-12-08 |
| [honey.md](Spec/01-food/honey.md) | ✅ | v1.17 | 2026-12-20 |
| [huangjiu.md](Spec/01-food/huangjiu.md) | ✅ | v1.2 | 2026-12-19 |
| [ice-cream.md](Spec/01-food/ice-cream.md) | ✅ | v1.11 | 2026-12-20 |
| [infant-food.md](Spec/01-food/infant-food.md) | ✅ | v1.3 | 2026-12-19 |
| [infant-formula.md](Spec/01-food/infant-formula.md) | ✅ | v1.2 | 2026-12-10 |
| [instant-noodles.md](Spec/01-food/instant-noodles.md) | ✅ | v2.3 | 2026-12-19 |
| [jelly.md](Spec/01-food/jelly.md) | ✅ | v1.3 | 2026-12-19 |
| [jellyfish.md](Spec/01-food/jellyfish.md) | ✅ | v1.6 | 2026-12-19 |
| [jubaoyuan.md](Spec/01-food/jubaoyuan.md) | ✅ | v1.0 | 2026-12-09 |
| [juice.md](Spec/01-food/juice.md) | ✅ | v1.11 | 2026-12-19 |
| [kids-snacks.md](Spec/01-food/kids-snacks.md) | ✅ | v1.4 | 2026-12-16 |
| [lamb-skewers.md](Spec/01-food/lamb-skewers.md) | ✅ | v1.0 | 2026-12-08 |
| [lemon-water.md](Spec/01-food/lemon-water.md) | ✅ | v1.2 | 2026-12-19 |
| [liquor.md](Spec/01-food/liquor.md) | ✅ | v2.20 | 2026-12-20 |
| [luckin.md](Spec/01-food/luckin.md) | ✅ | v2.1 | 2026-12-08 |
| [meat-skewers.md](Spec/01-food/meat-skewers.md) | ✅ | v1.1 | 2026-12-19 |
| [milk-powder.md](Spec/01-food/milk-powder.md) | ✅ | v1.2 | 2026-12-19 |
| [milk-tea.md](Spec/01-food/milk-tea.md) | ✅ | v1.5 | 2026-12-08 |
| [mixue.md](Spec/01-food/mixue.md) | ✅ | v1.2 | 2026-12-10 |
| [mooncake-packaging.md](Spec/01-food/mooncake-packaging.md) | ✅ | v1.1 | 2026-12-08 |
| [msg.md](Spec/01-food/msg.md) | ✅ | v1.1 | 2026-12-10 |
| [mutton.md](Spec/01-food/mutton.md) | ✅ | v1.2 | 2026-12-19 |
| [nutrition.md](Spec/01-food/nutrition.md) | ✅ | v1.2 | 2026-12-10 |
| [nuts.md](Spec/01-food/nuts.md) | ✅ | v2.13 | 2026-12-20 |
| [oyster-sauce.md](Spec/01-food/oyster-sauce.md) | ✅ | v1.2 | 2026-12-19 |
| [pet-food.md](Spec/01-food/pet-food.md) | ✅ | v1.2 | 2026-12-08 |
| [pickles.md](Spec/01-food/pickles.md) | ✅ | v1.24 | 2026-12-19 |
| [plant-protein-drinks.md](Spec/01-food/plant-protein-drinks.md) | ✅ | v1.3 | 2026-12-19 |
| [pork.md](Spec/01-food/pork.md) | ✅ | v1.11 | 2026-12-20 |
| [poultry.md](Spec/01-food/poultry.md) | ✅ | v1.12 | 2026-12-20 |
| [prepared-food.md](Spec/01-food/prepared-food.md) | ✅ | v1.8 | 2026-12-19 |
| [puffed-food.md](Spec/01-food/puffed-food.md) | ✅ | v1.11 | 2026-12-20 |
| [qixian.md](Spec/01-food/qixian.md) | ✅ | v1.1 | 2026-12-08 |
| [quick-rice-noodles.md](Spec/01-food/quick-rice-noodles.md) | ✅ | v1.7 | 2026-12-20 |
| [ready-to-eat-salad.md](Spec/01-food/ready-to-eat-salad.md) | ✅ | v1.0 | 2026-12-10 |
| [restaurant-food.md](Spec/01-food/restaurant-food.md) | ✅ | v4.2 | 2026-12-19 |
| [reusable-tableware.md](Spec/01-food/reusable-tableware.md) | ✅ | v4.26 | 2026-12-20 |
| [rice-cake.md](Spec/01-food/rice-cake.md) | ✅ | v1.10 | 2026-12-19 |
| [rice.md](Spec/01-food/rice.md) | ✅ | v1.7 | 2026-12-19 |
| [salt.md](Spec/01-food/salt.md) | ✅ | v1.1 | 2026-12-19 |
| [sams.md](Spec/01-food/sams.md) | ✅ | v1.2 | 2026-12-08 |
| [seaweed.md](Spec/01-food/seaweed.md) | ✅ | v1.0 | 2026-12-10 |
| [shanzhai-food.md](Spec/01-food/shanzhai-food.md) | ✅ | v1.1 | 2026-12-08 |
| [shellfish.md](Spec/01-food/shellfish.md) | ✅ | v1.5 | 2026-12-19 |
| [shrimp.md](Spec/01-food/shrimp.md) | ✅ | v1.6 | 2026-12-19 |
| [solid-beverage.md](Spec/01-food/solid-beverage.md) | ✅ | v1.11 | 2026-12-19 |
| [soy-products.md](Spec/01-food/soy-products.md) | ✅ | v1.18 | 2026-12-19 |
| [soy-sauce.md](Spec/01-food/soy-sauce.md) | ✅ | v1.19 | 2026-12-20 |
| [spice.md](Spec/01-food/spice.md) | ✅ | v1.11 | 2026-12-20 |
| [spicy-strips.md](Spec/01-food/spicy-strips.md) | ✅ | v1.1 | 2026-12-08 |
| [steamed-bun.md](Spec/01-food/steamed-bun.md) | ✅ | v1.19 | 2026-12-20 |
| [sugar-coated-fruit.md](Spec/01-food/sugar-coated-fruit.md) | ✅ | v1.0 | 2026-12-10 |
| [sugar.md](Spec/01-food/sugar.md) | ✅ | v1.19 | 2026-12-20 |
| [supplements.md](Spec/01-food/supplements.md) | ✅ | v2.4 | 2026-12-19 |
| [tea.md](Spec/01-food/tea.md) | ✅ | v1.15 | 2026-12-20 |
| [vegetables.md](Spec/01-food/vegetables.md) | ✅ | v3.26 | 2026-12-20 |
| [vermicelli.md](Spec/01-food/vermicelli.md) | ✅ | v1.15 | 2026-12-20 |
| [vinegar.md](Spec/01-food/vinegar.md) | ✅ | v1.22 | 2026-12-20 |
| [vitamin-c.md](Spec/01-food/vitamin-c.md) | ✅ | v1.0 | 2026-12-10 |
| [vitamins.md](Spec/01-food/vitamins.md) | ✅ | v1.0 | 2026-12-10 |
| [water.md](Spec/01-food/water.md) | ✅ | v2.18 | 2026-12-20 |
| [wet-rice-noodles.md](Spec/01-food/wet-rice-noodles.md) | ✅ | v1.1 | 2026-12-19 |
| [wine.md](Spec/01-food/wine.md) | ✅ | v1.0 | 2026-12-10 |
| [yogurt.md](Spec/01-food/yogurt.md) | ✅ | v1.4 | 2026-12-19 |

### 服装（`02-clothing`）

| 页面 | 状态 | 版本 | 最近更新 |
| ---- | ---- | ---- | ---- |
| [accessories.md](Spec/02-clothing/accessories.md) | ✅ | v1.2 | 2026-12-14 |
| [activewear.md](Spec/02-clothing/activewear.md) | ✅ | v1.1 | 2026-12-08 |
| [bags.md](Spec/02-clothing/bags.md) | ✅ | v1.2 | 2026-12-14 |
| [bosideng.md](Spec/02-clothing/bosideng.md) | ✅ | v1.1 | 2026-12-08 |
| [chinese-style.md](Spec/02-clothing/chinese-style.md) | ✅ | v1.1 | 2026-12-08 |
| [down-jacket.md](Spec/02-clothing/down-jacket.md) | ✅ | v1.1 | 2026-12-08 |
| [elderly-wear.md](Spec/02-clothing/elderly-wear.md) | ✅ | v1.1 | 2026-12-08 |
| [fashion-quality.md](Spec/02-clothing/fashion-quality.md) | ✅ | v1.1 | 2026-12-08 |
| [fleece-top.md](Spec/02-clothing/fleece-top.md) | ✅ | v1.2 | 2026-12-08 |
| [hm.md](Spec/02-clothing/hm.md) | ✅ | v1.3 | 2026-12-12 |
| [hosiery-leggings.md](Spec/02-clothing/hosiery-leggings.md) | ✅ | v1.1 | 2026-12-08 |
| [knitwear.md](Spec/02-clothing/knitwear.md) | ✅ | v1.1 | 2026-12-08 |
| [leather.md](Spec/02-clothing/leather.md) | ✅ | v1.1 | 2026-12-08 |
| [lining.md](Spec/02-clothing/lining.md) | ✅ | v1.1 | 2026-12-08 |
| [loungewear.md](Spec/02-clothing/loungewear.md) | ✅ | v1.1 | 2026-12-08 |
| [nike.md](Spec/02-clothing/nike.md) | ✅ | v1.1 | 2026-12-08 |
| [outerwear-suit.md](Spec/02-clothing/outerwear-suit.md) | ✅ | v1.1 | 2026-12-08 |
| [outlet-vs-counter.md](Spec/02-clothing/outlet-vs-counter.md) | ✅ | v1.1 | 2026-12-08 |
| [rainwear.md](Spec/02-clothing/rainwear.md) | ✅ | v1.4 | 2026-12-18 |
| [school-uniform.md](Spec/02-clothing/school-uniform.md) | ✅ | v1.2 | 2026-12-08 |
| [sevenwolves.md](Spec/02-clothing/sevenwolves.md) | ✅ | v1.1 | 2026-12-08 |
| [shirt.md](Spec/02-clothing/shirt.md) | ✅ | v1.1 | 2026-12-08 |
| [shoes.md](Spec/02-clothing/shoes.md) | ✅ | v1.1 | 2026-12-08 |
| [skirts-dresses.md](Spec/02-clothing/skirts-dresses.md) | ✅ | v1.1 | 2026-12-08 |
| [socks.md](Spec/02-clothing/socks.md) | ✅ | v1.2 | 2026-12-08 |
| [sun-protective-clothing.md](Spec/02-clothing/sun-protective-clothing.md) | ✅ | v1.1 | 2026-12-08 |
| [sweatshirt.md](Spec/02-clothing/sweatshirt.md) | ✅ | v1.1 | 2026-12-08 |
| [synthetic-fabric.md](Spec/02-clothing/synthetic-fabric.md) | ✅ | v1.4 | 2026-12-28 |
| [trousers.md](Spec/02-clothing/trousers.md) | ✅ | v1.2 | 2026-12-08 |
| [tshirt.md](Spec/02-clothing/tshirt.md) | ✅ | v1.1 | 2026-12-08 |
| [underwear-pants.md](Spec/02-clothing/underwear-pants.md) | ✅ | v1.3 | 2026-12-08 |
| [underwear.md](Spec/02-clothing/underwear.md) | ✅ | v1.2 | 2026-12-08 |
| [uniqlo.md](Spec/02-clothing/uniqlo.md) | ✅ | v1.1 | 2026-12-08 |

### 居家 / 家电 / 出行硬件（`03-living`）

| 页面 | 状态 | 版本 | 最近更新 |
| ---- | ---- | ---- | ---- |
| [aima.md](Spec/03-living/aima.md) | ✅ | v1.0 | 2026-11-30 |
| [air-conditioner.md](Spec/03-living/air-conditioner.md) | ✅ | v1.1 | 2026-11-30 |
| [air-freshener.md](Spec/03-living/air-freshener.md) | ✅ | v1.1 | 2026-12-10 |
| [air-fryer.md](Spec/03-living/air-fryer.md) | ✅ | v1.1 | 2026-11-30 |
| [air-monitor.md](Spec/03-living/air-monitor.md) | ✅ | v1.0 | 2026-12-15 |
| [air-purifier.md](Spec/03-living/air-purifier.md) | ✅ | v0.9 | 2026-12-18 |
| [bath-heater.md](Spec/03-living/bath-heater.md) | ✅ | v1.0 | 2026-12-18 |
| [bathroom-cabinet.md](Spec/03-living/bathroom-cabinet.md) | ✅ | v1.0 | 2026-11-30 |
| [bedding.md](Spec/03-living/bedding.md) | ✅ | v1.3 | 2026-12-16 |
| [bicycle.md](Spec/03-living/bicycle.md) | ✅ | v1.0 | 2026-11-30 |
| [blanket.md](Spec/03-living/blanket.md) | ✅ | v1.0 | 2026-11-30 |
| [blender.md](Spec/03-living/blender.md) | ✅ | v1.1 | 2026-12-18 |
| [board-paint.md](Spec/03-living/board-paint.md) | ✅ | v1.0 | 2026-11-30 |
| [boyang.md](Spec/03-living/boyang.md) | ✅ | v1.0 | 2026-11-30 |
| [canhuaniangniang.md](Spec/03-living/canhuaniangniang.md) | ✅ | v1.0 | 2026-11-30 |
| [car-accessories.md](Spec/03-living/car-accessories.md) | ✅ | v1.0 | 2026-12-01 |
| [ciyun.md](Spec/03-living/ciyun.md) | ✅ | v1.0 | 2026-11-30 |
| [clothes-dryer.md](Spec/03-living/clothes-dryer.md) | ✅ | v1.1 | 2026-12-10 |
| [coffee-juicer.md](Spec/03-living/coffee-juicer.md) | ✅ | v1.1 | 2026-12-10 |
| [curtain-rug.md](Spec/03-living/curtain-rug.md) | ✅ | v0.9 | 2026-12-15 |
| [dehumidifier.md](Spec/03-living/dehumidifier.md) | ✅ | v0.8 | 2026-11-30 |
| [dishwasher.md](Spec/03-living/dishwasher.md) | ✅ | v1.1 | 2026-11-30 |
| [dji.md](Spec/03-living/dji.md) | ✅ | v1.0 | 2026-12-13 |
| [drain.md](Spec/03-living/drain.md) | ✅ | v1.1 | 2026-12-10 |
| [drying-rack.md](Spec/03-living/drying-rack.md) | ✅ | v1.2 | 2026-12-18 |
| [e-bike-charger.md](Spec/03-living/e-bike-charger.md) | ✅ | v1.0 | 2026-11-30 |
| [e-bike.md](Spec/03-living/e-bike.md) | ✅ | v1.2 | 2026-12-03 |
| [e-motorcycle.md](Spec/03-living/e-motorcycle.md) | ✅ | v1.0 | 2026-12-03 |
| [electric-blanket.md](Spec/03-living/electric-blanket.md) | ✅ | v1.5 | 2026-12-16 |
| [electric-fan.md](Spec/03-living/electric-fan.md) | ✅ | v1.2 | 2026-12-18 |
| [electric-water-blanket.md](Spec/03-living/electric-water-blanket.md) | ✅ | v1.0 | 2026-12-18 |
| [electric-water-heater.md](Spec/03-living/electric-water-heater.md) | ✅ | v1.3 | 2026-12-18 |
| [electrical.md](Spec/03-living/electrical.md) | ✅ | v1.0 | 2026-11-30 |
| [ev-bankrupt-brands.md](Spec/03-living/ev-bankrupt-brands.md) | ✅ | v1.1 | 2026-12-10 |
| [faucet-shower.md](Spec/03-living/faucet-shower.md) | ✅ | v1.1 | 2026-12-17 |
| [floor-scrubber.md](Spec/03-living/floor-scrubber.md) | ✅ | v1.1 | 2026-12-10 |
| [fuanna.md](Spec/03-living/fuanna.md) | ✅ | v1.1 | 2026-12-10 |
| [furniture.md](Spec/03-living/furniture.md) | ✅ | v1.0 | 2026-11-30 |
| [gas-alarm.md](Spec/03-living/gas-alarm.md) | ✅ | v1.0 | 2026-12-15 |
| [gas-boiler.md](Spec/03-living/gas-boiler.md) | ✅ | v1.0 | 2026-12-18 |
| [gas-stove.md](Spec/03-living/gas-stove.md) | ✅ | v1.1 | 2026-12-16 |
| [gas-water-heater.md](Spec/03-living/gas-water-heater.md) | ✅ | v1.1 | 2026-12-10 |
| [hand-dryer.md](Spec/03-living/hand-dryer.md) | ✅ | v1.2 | 2026-12-10 |
| [hand-warmer.md](Spec/03-living/hand-warmer.md) | ✅ | v1.1 | 2026-12-16 |
| [heater.md](Spec/03-living/heater.md) | ✅ | v1.3 | 2026-12-17 |
| [heating-pad.md](Spec/03-living/heating-pad.md) | ✅ | v1.0 | 2026-11-30 |
| [helmet.md](Spec/03-living/helmet.md) | ✅ | v1.0 | 2026-11-30 |
| [hengyuanxiang.md](Spec/03-living/hengyuanxiang.md) | ✅ | v1.0 | 2026-11-30 |
| [home-fire-kit.md](Spec/03-living/home-fire-kit.md) | ✅ | v1.0 | 2026-12-15 |
| [home-renovation.md](Spec/03-living/home-renovation.md) | ✅ | v1.1 | 2026-12-10 |
| [humidifier.md](Spec/03-living/humidifier.md) | ✅ | v1.5 | 2026-12-18 |
| [induction-cooker.md](Spec/03-living/induction-cooker.md) | ✅ | v1.1 | 2026-12-18 |
| [iron.md](Spec/03-living/iron.md) | ✅ | v1.2 | 2026-12-16 |
| [kettle.md](Spec/03-living/kettle.md) | ✅ | v1.4 | 2026-12-16 |
| [lighting.md](Spec/03-living/lighting.md) | ✅ | v1.1 | 2026-12-14 |
| [luolai.md](Spec/03-living/luolai.md) | ✅ | v1.0 | 2026-11-30 |
| [massager.md](Spec/03-living/massager.md) | ✅ | v1.0 | 2026-12-18 |
| [mattress.md](Spec/03-living/mattress.md) | ✅ | v1.1 | 2026-12-10 |
| [microwave.md](Spec/03-living/microwave.md) | ✅ | v0.8 | 2026-11-30 |
| [mite-cleaner.md](Spec/03-living/mite-cleaner.md) | ✅ | v0.8 | 2026-11-30 |
| [new-energy-car.md](Spec/03-living/new-energy-car.md) | ✅ | v1.2 | 2026-12-08 |
| [ninebot.md](Spec/03-living/ninebot.md) | ✅ | v1.0 | 2026-11-30 |
| [niu.md](Spec/03-living/niu.md) | ✅ | v1.1 | 2026-12-10 |
| [office-chair.md](Spec/03-living/office-chair.md) | ✅ | v1.1 | 2026-11-30 |
| [oven.md](Spec/03-living/oven.md) | ✅ | v1.1 | 2026-12-18 |
| [pressure-cooker.md](Spec/03-living/pressure-cooker.md) | ✅ | v1.1 | 2026-12-10 |
| [qianhuang.md](Spec/03-living/qianhuang.md) | ✅ | v1.0 | 2026-11-30 |
| [range-hood.md](Spec/03-living/range-hood.md) | ✅ | v1.2 | 2026-12-18 |
| [refrigerator.md](Spec/03-living/refrigerator.md) | ✅ | v1.3 | 2026-12-18 |
| [rice-cooker.md](Spec/03-living/rice-cooker.md) | ✅ | v1.2 | 2026-12-18 |
| [robot-vacuum.md](Spec/03-living/robot-vacuum.md) | ✅ | v0.9 | 2026-11-30 |
| [ruibai.md](Spec/03-living/ruibai.md) | ✅ | v1.0 | 2026-11-30 |
| [ruide.md](Spec/03-living/ruide.md) | ✅ | v1.0 | 2026-11-30 |
| [scooter.md](Spec/03-living/scooter.md) | ✅ | v1.0 | 2026-11-30 |
| [security-camera.md](Spec/03-living/security-camera.md) | ✅ | v1.0 | 2026-11-30 |
| [shanshui.md](Spec/03-living/shanshui.md) | ✅ | v1.0 | 2026-11-30 |
| [shower-set.md](Spec/03-living/shower-set.md) | ✅ | v1.0 | 2026-12-17 |
| [shuixing.md](Spec/03-living/shuixing.md) | ✅ | v1.1 | 2026-12-10 |
| [silk-quilt.md](Spec/03-living/silk-quilt.md) | ✅ | v1.0 | 2026-11-30 |
| [small-heater.md](Spec/03-living/small-heater.md) | ✅ | v1.1 | 2026-12-18 |
| [smart-lock.md](Spec/03-living/smart-lock.md) | ✅ | v1.1 | 2026-11-30 |
| [sofa.md](Spec/03-living/sofa.md) | ✅ | v1.0 | 2026-11-30 |
| [sterilizer-cabinet.md](Spec/03-living/sterilizer-cabinet.md) | ✅ | v1.0 | 2026-12-18 |
| [swim-ring.md](Spec/03-living/swim-ring.md) | ✅ | v1.1 | 2026-12-11 |
| [taihuxue.md](Spec/03-living/taihuxue.md) | ✅ | v1.0 | 2026-11-30 |
| [tile.md](Spec/03-living/tile.md) | ✅ | v1.0 | 2026-11-30 |
| [toilet.md](Spec/03-living/toilet.md) | ✅ | v1.3 | 2026-12-18 |
| [tv-projector.md](Spec/03-living/tv-projector.md) | ✅ | v1.0 | 2026-12-18 |
| [ventilation-fan.md](Spec/03-living/ventilation-fan.md) | ✅ | v1.0 | 2026-11-30 |
| [washing-machine.md](Spec/03-living/washing-machine.md) | ✅ | v1.1 | 2026-12-10 |
| [water-dispenser.md](Spec/03-living/water-dispenser.md) | ✅ | v1.3 | 2026-12-16 |
| [water-purifier.md](Spec/03-living/water-purifier.md) | ✅ | v1.2 | 2026-12-18 |
| [winter-sports.md](Spec/03-living/winter-sports.md) | ✅ | v1.0 | 2026-12-06 |
| [xinyuan.md](Spec/03-living/xinyuan.md) | ✅ | v1.0 | 2026-11-30 |
| [yadea.md](Spec/03-living/yadea.md) | ✅ | v1.0 | 2026-11-30 |
| [yinsang.md](Spec/03-living/yinsang.md) | ✅ | v1.0 | 2026-11-30 |

### 出行（`04-travel`）

| 页面 | 状态 | 版本 | 最近更新 |
| ---- | ---- | ---- | ---- |
| [car-fluids.md](Spec/04-travel/car-fluids.md) | ✅ | v1.1 | 2026-11-30 |
| [lodging.md](Spec/04-travel/lodging.md) | ✅ | v1.0 | 2026-11-30 |
| [ride-hailing.md](Spec/04-travel/ride-hailing.md) | ✅ | v1.0 | 2026-12-18 |
| [travel-agency.md](Spec/04-travel/travel-agency.md) | ✅ | v1.0 | 2026-12-10 |
| [travel-pitfalls.md](Spec/04-travel/travel-pitfalls.md) | ✅ | v1.0 | 2026-11-30 |

### 日化 / 日用（`05-daily-use`）

| 页面 | 状态 | 版本 | 最近更新 |
| ---- | ---- | ---- | ---- |
| [apple-accessory.md](Spec/05-daily-use/apple-accessory.md) | ✅ | v1.1 | 2026-12-10 |
| [bath-towel.md](Spec/05-daily-use/bath-towel.md) | ✅ | v1.0 | 2026-12-11 |
| [beauty-device.md](Spec/05-daily-use/beauty-device.md) | ✅ | v1.2 | 2026-12-18 |
| [body-wash.md](Spec/05-daily-use/body-wash.md) | ✅ | v1.4 | 2026-12-16 |
| [ceramics.md](Spec/05-daily-use/ceramics.md) | ✅ | v1.0 | 2026-11-30 |
| [charging-cable.md](Spec/05-daily-use/charging-cable.md) | ✅ | v1.1 | 2026-12-10 |
| [clogs.md](Spec/05-daily-use/clogs.md) | ✅ | v1.0 | 2026-12-08 |
| [common-meds.md](Spec/05-daily-use/common-meds.md) | ✅ | v1.0 | 2026-12-15 |
| [contact-lens.md](Spec/05-daily-use/contact-lens.md) | ✅ | v1.1 | 2026-12-10 |
| [cookware.md](Spec/05-daily-use/cookware.md) | ✅ | v1.0 | 2026-11-30 |
| [cosmetics.md](Spec/05-daily-use/cosmetics.md) | ✅ | v1.1 | 2026-12-10 |
| [cutting-board.md](Spec/05-daily-use/cutting-board.md) | ✅ | v1.0 | 2026-11-30 |
| [daily-items.md](Spec/05-daily-use/daily-items.md) | ✅ | v1.1 | 2026-12-10 |
| [detergent-liquid.md](Spec/05-daily-use/detergent-liquid.md) | ✅ | v1.1 | 2026-11-30 |
| [dish-soap.md](Spec/05-daily-use/dish-soap.md) | ✅ | v1.0 | 2026-12-10 |
| [disinfectant.md](Spec/05-daily-use/disinfectant.md) | ✅ | v1.0 | 2026-12-16 |
| [disposable-tableware.md](Spec/05-daily-use/disposable-tableware.md) | ✅ | v1.1 | 2026-12-14 |
| [disposable-underwear.md](Spec/05-daily-use/disposable-underwear.md) | ✅ | v1.0 | 2026-11-30 |
| [earphones.md](Spec/05-daily-use/earphones.md) | ✅ | v1.1 | 2026-12-10 |
| [face-cream.md](Spec/05-daily-use/face-cream.md) | ✅ | v1.2 | 2026-12-11 |
| [food-container.md](Spec/05-daily-use/food-container.md) | ✅ | v1.1 | 2026-12-18 |
| [food-wrap.md](Spec/05-daily-use/food-wrap.md) | ✅ | v1.0 | 2026-11-30 |
| [foot-bath.md](Spec/05-daily-use/foot-bath.md) | ✅ | v1.2 | 2026-12-18 |
| [garment-steamer.md](Spec/05-daily-use/garment-steamer.md) | ✅ | v1.2 | 2026-12-18 |
| [glasses.md](Spec/05-daily-use/glasses.md) | ✅ | v1.2 | 2026-12-18 |
| [gold.md](Spec/05-daily-use/gold.md) | ✅ | v1.1 | 2026-12-10 |
| [hairdryer.md](Spec/05-daily-use/hairdryer.md) | ✅ | v1.2 | 2026-12-18 |
| [hand-wash.md](Spec/05-daily-use/hand-wash.md) | ✅ | v1.2 | 2026-12-17 |
| [home-medical-device.md](Spec/05-daily-use/home-medical-device.md) | ✅ | v1.0 | 2026-12-18 |
| [home-medkit.md](Spec/05-daily-use/home-medkit.md) | ✅ | v1.1 | 2026-12-15 |
| [huawei.md](Spec/05-daily-use/huawei.md) | ✅ | v1.1 | 2026-12-10 |
| [kao.md](Spec/05-daily-use/kao.md) | ✅ | v1.0 | 2026-11-30 |
| [kids-toothpaste.md](Spec/05-daily-use/kids-toothpaste.md) | ✅ | v1.1 | 2026-12-11 |
| [laptop.md](Spec/05-daily-use/laptop.md) | ✅ | v0.9 | 2026-11-30 |
| [laundry-powder.md](Spec/05-daily-use/laundry-powder.md) | ✅ | v1.1 | 2026-11-30 |
| [lion.md](Spec/05-daily-use/lion.md) | ✅ | v1.1 | 2026-12-10 |
| [luggage.md](Spec/05-daily-use/luggage.md) | ✅ | v1.1 | 2026-11-30 |
| [mask.md](Spec/05-daily-use/mask.md) | ✅ | v1.2 | 2026-12-14 |
| [maternity.md](Spec/05-daily-use/maternity.md) | ✅ | v1.0 | 2026-12-01 |
| [medicated-patch.md](Spec/05-daily-use/medicated-patch.md) | ✅ | v1.0 | 2026-12-10 |
| [mosquito.md](Spec/05-daily-use/mosquito.md) | ✅ | v1.2 | 2026-12-18 |
| [oem-licensed.md](Spec/05-daily-use/oem-licensed.md) | ✅ | v1.1 | 2026-12-10 |
| [pc-desk-setup.md](Spec/05-daily-use/pc-desk-setup.md) | ✅ | v1.0 | 2026-12-18 |
| [pc-parts.md](Spec/05-daily-use/pc-parts.md) | ✅ | v1.0 | 2026-11-30 |
| [pet-supplies.md](Spec/05-daily-use/pet-supplies.md) | ✅ | v1.0 | 2026-12-01 |
| [phone-case.md](Spec/05-daily-use/phone-case.md) | ✅ | v1.1 | 2026-12-10 |
| [phone-charger.md](Spec/05-daily-use/phone-charger.md) | ✅ | v1.0 | 2026-12-03 |
| [power-bank.md](Spec/05-daily-use/power-bank.md) | ✅ | v1.3 | 2026-12-17 |
| [power-strip.md](Spec/05-daily-use/power-strip.md) | ✅ | v1.1 | 2026-12-18 |
| [protective-gear.md](Spec/05-daily-use/protective-gear.md) | ✅ | v1.2 | 2026-12-14 |
| [router.md](Spec/05-daily-use/router.md) | ✅ | v1.1 | 2026-12-18 |
| [sandals.md](Spec/05-daily-use/sandals.md) | ✅ | v1.0 | 2026-12-08 |
| [shampoo.md](Spec/05-daily-use/shampoo.md) | ✅ | v1.1 | 2026-12-10 |
| [shaver.md](Spec/05-daily-use/shaver.md) | ✅ | v1.0 | 2026-11-30 |
| [slippers.md](Spec/05-daily-use/slippers.md) | ✅ | v1.4 | 2026-12-15 |
| [smartphone.md](Spec/05-daily-use/smartphone.md) | ✅ | v0.9 | 2026-12-15 |
| [soap.md](Spec/05-daily-use/soap.md) | ✅ | v1.1 | 2026-12-17 |
| [sunscreen.md](Spec/05-daily-use/sunscreen.md) | ✅ | v1.2 | 2026-12-10 |
| [swim-gear.md](Spec/05-daily-use/swim-gear.md) | ✅ | v2.0 | 2026-12-11 |
| [swimwear.md](Spec/05-daily-use/swimwear.md) | ✅ | v1.0 | 2026-12-11 |
| [thermos.md](Spec/05-daily-use/thermos.md) | ✅ | v1.0 | 2026-12-18 |
| [tissue.md](Spec/05-daily-use/tissue.md) | ✅ | v1.1 | 2026-11-30 |
| [toothbrush.md](Spec/05-daily-use/toothbrush.md) | ✅ | v1.2 | 2026-12-11 |
| [toothpaste.md](Spec/05-daily-use/toothpaste.md) | ✅ | v1.1 | 2026-12-17 |
| [towel.md](Spec/05-daily-use/towel.md) | ✅ | v2.1 | 2026-12-17 |
| [wearable.md](Spec/05-daily-use/wearable.md) | ✅ | v0.8 | 2026-11-30 |
| [wet-toilet-paper.md](Spec/05-daily-use/wet-toilet-paper.md) | ✅ | v1.0 | 2026-12-21 |
| [women.md](Spec/05-daily-use/women.md) | ✅ | v1.0 | 2026-11-30 |

### 儿童（`06-kids`）

| 页面 | 状态 | 版本 | 最近更新 |
| ---- | ---- | ---- | ---- |
| [baby-carrier.md](Spec/06-kids/baby-carrier.md) | ✅ | v1.0 | 2026-11-30 |
| [baby-crib.md](Spec/06-kids/baby-crib.md) | ✅ | v1.0 | 2026-11-30 |
| [baby-food-maker.md](Spec/06-kids/baby-food-maker.md) | ✅ | v1.0 | 2026-11-30 |
| [baby-laundry.md](Spec/06-kids/baby-laundry.md) | ✅ | v1.0 | 2026-11-30 |
| [bottles.md](Spec/06-kids/bottles.md) | ✅ | v1.0 | 2026-11-30 |
| [diapers.md](Spec/06-kids/diapers.md) | ✅ | v0.9 | 2026-11-30 |
| [hair-clipper.md](Spec/06-kids/hair-clipper.md) | ✅ | v1.1 | 2026-12-10 |
| [high-chair.md](Spec/06-kids/high-chair.md) | ✅ | v1.0 | 2026-11-30 |
| [kids-bath.md](Spec/06-kids/kids-bath.md) | ✅ | v1.2 | 2026-12-11 |
| [kids-bedding.md](Spec/06-kids/kids-bedding.md) | ✅ | v1.0 | 2026-11-30 |
| [kids-clothing.md](Spec/06-kids/kids-clothing.md) | ✅ | v1.3 | 2026-12-14 |
| [kids-cup.md](Spec/06-kids/kids-cup.md) | ✅ | v0.8 | 2026-11-30 |
| [kids-down-jacket.md](Spec/06-kids/kids-down-jacket.md) | ✅ | v1.1 | 2026-12-08 |
| [kids-furniture.md](Spec/06-kids/kids-furniture.md) | ✅ | v1.0 | 2026-11-30 |
| [kids-products.md](Spec/06-kids/kids-products.md) | ✅ | v1.0 | 2026-11-30 |
| [kids-thermos.md](Spec/06-kids/kids-thermos.md) | ✅ | v1.0 | 2026-11-30 |
| [play-mat.md](Spec/06-kids/play-mat.md) | ✅ | v1.0 | 2026-11-30 |
| [primary-school.md](Spec/06-kids/primary-school.md) | ✅ | v1.0 | 2026-11-30 |
| [rain-gear.md](Spec/06-kids/rain-gear.md) | ✅ | v1.1 | 2026-12-08 |
| [safety-gate.md](Spec/06-kids/safety-gate.md) | ✅ | v1.0 | 2026-11-30 |
| [safety-seat.md](Spec/06-kids/safety-seat.md) | ✅ | v1.0 | 2026-11-30 |
| [school-supplies.md](Spec/06-kids/school-supplies.md) | ✅ | v1.3 | 2026-12-17 |
| [shoes.md](Spec/06-kids/shoes.md) | ✅ | v1.2 | 2026-12-11 |
| [stroller.md](Spec/06-kids/stroller.md) | ✅ | v1.1 | 2026-11-30 |
| [study-desk.md](Spec/06-kids/study-desk.md) | ✅ | v1.0 | 2026-11-30 |
| [study-lamp.md](Spec/06-kids/study-lamp.md) | ✅ | v1.1 | 2026-12-10 |
| [tableware.md](Spec/06-kids/tableware.md) | ✅ | v1.0 | 2026-11-30 |
| [toddler-shoes.md](Spec/06-kids/toddler-shoes.md) | ✅ | v1.0 | 2026-11-30 |
| [toxic-textbooks.md](Spec/06-kids/toxic-textbooks.md) | ✅ | v1.1 | 2026-12-10 |
| [toys.md](Spec/06-kids/toys.md) | ✅ | v1.5 | 2026-11-30 |
| [walker.md](Spec/06-kids/walker.md) | ✅ | v1.0 | 2026-11-30 |
| [watch.md](Spec/06-kids/watch.md) | ✅ | v0.8 | 2026-11-30 |
| [wipes.md](Spec/06-kids/wipes.md) | ✅ | v1.0 | 2026-11-30 |

### 服务 / 预付（`07-services`）

| 页面 | 状态 | 版本 | 最近更新 |
| ---- | ---- | ---- | ---- |
| [beauty-salon-prepaid.md](Spec/07-services/beauty-salon-prepaid.md) | ✅ | v1.0 | 2026-12-01 |
| [blue-planet.md](Spec/07-services/blue-planet.md) | ✅ | v1.0 | 2026-11-30 |
| [capitaland.md](Spec/07-services/capitaland.md) | ✅ | v1.0 | 2026-11-30 |
| [car-rental.md](Spec/07-services/car-rental.md) | ✅ | v1.0 | 2026-12-01 |
| [cert-exam-scams.md](Spec/07-services/cert-exam-scams.md) | ✅ | v1.0 | 2026-12-01 |
| [courses.md](Spec/07-services/courses.md) | ✅ | v1.0 | 2026-11-30 |
| [dental.md](Spec/07-services/dental.md) | ✅ | v1.0 | 2026-11-30 |
| [driving-schools.md](Spec/07-services/driving-schools.md) | ✅ | v1.0 | 2026-12-01 |
| [funeral-goods.md](Spec/07-services/funeral-goods.md) | ✅ | v1.0 | 2026-12-01 |
| [funeral-services.md](Spec/07-services/funeral-services.md) | ✅ | v1.0 | 2026-12-01 |
| [gift-box.md](Spec/07-services/gift-box.md) | ✅ | v1.0 | 2026-12-16 |
| [gym.md](Spec/07-services/gym.md) | ✅ | v1.0 | 2026-11-30 |
| [home-cleaning.md](Spec/07-services/home-cleaning.md) | ✅ | v1.0 | 2026-12-01 |
| [home-repair.md](Spec/07-services/home-repair.md) | ✅ | v1.0 | 2026-11-30 |
| [housekeeping.md](Spec/07-services/housekeeping.md) | ✅ | v1.0 | 2026-12-01 |
| [loan-intermediary.md](Spec/07-services/loan-intermediary.md) | ✅ | v1.0 | 2026-12-01 |
| [mall-prepaid.md](Spec/07-services/mall-prepaid.md) | ✅ | v1.0 | 2026-11-30 |
| [marriage-agency.md](Spec/07-services/marriage-agency.md) | ✅ | v1.1 | 2026-12-01 |
| [medical-aesthetic.md](Spec/07-services/medical-aesthetic.md) | ✅ | v1.0 | 2026-11-30 |
| [membership.md](Spec/07-services/membership.md) | ✅ | v1.0 | 2026-11-30 |
| [moving.md](Spec/07-services/moving.md) | ✅ | v1.0 | 2026-11-30 |
| [online-services.md](Spec/07-services/online-services.md) | ✅ | v1.0 | 2026-12-01 |
| [pet-funeral.md](Spec/07-services/pet-funeral.md) | ✅ | v1.0 | 2026-12-01 |
| [pet-hospital.md](Spec/07-services/pet-hospital.md) | ✅ | v1.0 | 2026-11-30 |
| [postpartum-center.md](Spec/07-services/postpartum-center.md) | ✅ | v1.0 | 2026-11-30 |
| [prepaid-card-rules.md](Spec/07-services/prepaid-card-rules.md) | ✅ | v1.0 | 2026-12-01 |
| [prepaid-scams.md](Spec/07-services/prepaid-scams.md) | ✅ | v1.0 | 2026-11-30 |
| [renovation.md](Spec/07-services/renovation.md) | ✅ | v1.0 | 2026-11-30 |
| [rental-housing.md](Spec/07-services/rental-housing.md) | ✅ | v1.0 | 2026-12-18 |
| [runaway-brands.md](Spec/07-services/runaway-brands.md) | ✅ | v1.0 | 2026-11-30 |
| [study-tour.md](Spec/07-services/study-tour.md) | ✅ | v1.0 | 2026-11-30 |
| [training-closure.md](Spec/07-services/training-closure.md) | ✅ | v1.0 | 2026-12-01 |
| [wanda.md](Spec/07-services/wanda.md) | ✅ | v1.0 | 2026-11-30 |
| [wanxianghui.md](Spec/07-services/wanxianghui.md) | ✅ | v1.0 | 2026-11-30 |
| [wedding-services.md](Spec/07-services/wedding-services.md) | ✅ | v1.0 | 2026-12-01 |

### 抵制类（`08-boycott`）

| 页面 | 状态 | 版本 | 最近更新 |
| ---- | ---- | ---- | ---- |
| [boycott-discrimination.md](Spec/08-boycott/boycott-discrimination.md) | ✅ | v1.1 | 2026-12-14 |
| [china-boycott.md](Spec/08-boycott/china-boycott.md) | ✅ | v1.1 | 2026-12-14 |
| [pyramid-scheme.md](Spec/08-boycott/pyramid-scheme.md) | ✅ | v1.1 | 2026-12-14 |
| [toxic-celebrities.md](Spec/08-boycott/toxic-celebrities.md) | ✅ | v1.1 | 2026-12-14 |

### 方法与索引（`09-reference`）

| 页面 | 状态 | 版本 | 最近更新 |
| ---- | ---- | ---- | ---- |
| [315-exposed.md](Spec/09-reference/315-exposed.md) | ✅ | v1.0 | 2026-11-30 |
| [acquired-foreign-brands.md](Spec/09-reference/acquired-foreign-brands.md) | ✅ | v1.0 | 2026-11-30 |
| [additive-ledger.md](Spec/09-reference/additive-ledger.md) | ✅ | v1.4 | 2026-12-10 |
| [additives-abroad-banned.md](Spec/09-reference/additives-abroad-banned.md) | ✅ | v1.0 | 2026-12-10 |
| [backlog.md](Spec/09-reference/backlog.md) | ✅ | v5.43 | 2026-12-15 |
| [beijing-notices.md](Spec/09-reference/beijing-notices.md) | ✅ | v1.1 | 2026-12-13 |
| [catalog.md](Spec/09-reference/catalog.md) | ✅ | v1.0 | 2026-12-02 |
| [cca-tests.md](Spec/09-reference/cca-tests.md) | ✅ | v1.0 | 2026-11-30 |
| [anhui-cities-2026.md](Spec/09-reference/cities/anhui-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [fujian-cities-2026.md](Spec/09-reference/cities/fujian-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [gansu-cities-2026.md](Spec/09-reference/cities/gansu-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [guangdong-cities-2026.md](Spec/09-reference/cities/guangdong-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [guangxi-cities-2026.md](Spec/09-reference/cities/guangxi-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [guizhou-cities-2026.md](Spec/09-reference/cities/guizhou-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [hainan-cities-2026.md](Spec/09-reference/cities/hainan-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [hebei-cities-2026.md](Spec/09-reference/cities/hebei-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [heilongjiang-cities-2026.md](Spec/09-reference/cities/heilongjiang-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [henan-cities-2026.md](Spec/09-reference/cities/henan-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [hubei-cities-2026.md](Spec/09-reference/cities/hubei-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [hunan-cities-2026.md](Spec/09-reference/cities/hunan-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [jiangsu-cities-2026.md](Spec/09-reference/cities/jiangsu-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [jiangxi-cities-2026.md](Spec/09-reference/cities/jiangxi-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [jilin-cities-2026.md](Spec/09-reference/cities/jilin-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [liaoning-cities-2026.md](Spec/09-reference/cities/liaoning-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [neimenggu-cities-2026.md](Spec/09-reference/cities/neimenggu-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [ningxia-cities-2026.md](Spec/09-reference/cities/ningxia-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [qinghai-cities-2026.md](Spec/09-reference/cities/qinghai-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [shaanxi-cities-2026.md](Spec/09-reference/cities/shaanxi-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [shandong-cities-2026.md](Spec/09-reference/cities/shandong-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [shanxi-cities-2026.md](Spec/09-reference/cities/shanxi-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [sichuan-cities-2026.md](Spec/09-reference/cities/sichuan-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [xinjiang-cities-2026.md](Spec/09-reference/cities/xinjiang-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [xizang-cities-2026.md](Spec/09-reference/cities/xizang-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [yunnan-cities-2026.md](Spec/09-reference/cities/yunnan-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [zhejiang-cities-2026.md](Spec/09-reference/cities/zhejiang-cities-2026.md) | ✅ | v1.1 | 2026-12-12 |
| [city-2026-audit.md](Spec/09-reference/city-2026-audit.md) | ✅ | v1.0 | 2026-12-12 |
| [city-2026.md](Spec/09-reference/city-2026.md) | ✅ | v2.3 | 2026-12-12 |
| [coverage-matrix.md](Spec/09-reference/coverage-matrix.md) | ✅ | v1.1 | 2026-12-03 |
| [daily-risk-2026-12-17.md](Spec/09-reference/daily-risk-2026-12-17.md) | ✅ | v1.0 | 2026-12-17 |
| [daily-risk-2026-12-22.md](Spec/09-reference/daily-risk-2026-12-22.md) | ✅ | v1.0 | 2026-12-22 |
| [daily-risk-2026-12-23.md](Spec/09-reference/daily-risk-2026-12-23.md) | ✅ | v1.0 | 2026-12-23 |
| [daily-risk-2026-12-27.md](Spec/09-reference/daily-risk-2026-12-27.md) | ✅ | v1.0 | 2026-12-27 |
| [e-platforms.md](Spec/09-reference/e-platforms.md) | ✅ | v1.0 | 2026-11-30 |
| [faq.md](Spec/09-reference/faq.md) | ✅ | v1.0 | 2026-12-02 |
| [filler-list.md](Spec/09-reference/filler-list.md) | ✅ | v1.1 | 2026-12-02 |
| [gap-summary.md](Spec/09-reference/gap-summary.md) | ✅ | v1.1 | 2026-12-10 |
| [guangdong-notices.md](Spec/09-reference/guangdong-notices.md) | ✅ | v1.2 | 2026-11-30 |
| [hebei-notices.md](Spec/09-reference/hebei-notices.md) | ✅ | v1.0 | 2026-11-30 |
| [jilin-notices.md](Spec/09-reference/jilin-notices.md) | ✅ | v1.0 | 2026-11-30 |
| [jingzao.md](Spec/09-reference/jingzao.md) | ✅ | v1.0 | 2026-11-30 |
| [limit-gap-eu.md](Spec/09-reference/limit-gap-eu.md) | ✅ | v1.0 | 2026-12-10 |
| [live-commerce.md](Spec/09-reference/live-commerce.md) | ✅ | v1.0 | 2026-11-30 |
| [mass-brands.md](Spec/09-reference/mass-brands.md) | ✅ | v1.0 | 2026-11-30 |
| [muji.md](Spec/09-reference/muji.md) | ✅ | v1.0 | 2026-11-30 |
| [notice-digest-2026-12.md](Spec/09-reference/notice-digest-2026-12.md) | ✅ | v1.5 | 2026-12-14 |
| [official-feed.md](Spec/09-reference/official-feed.md) | ✅ | v1.1 | 2026-12-03 |
| [official-sources.md](Spec/09-reference/official-sources.md) | ✅ | v1.0 | 2026-11-30 |
| [provincial-2026.md](Spec/09-reference/provincial-2026.md) | ✅ | v3.4 | 2026-12-12 |
| [quick-lookup.md](Spec/09-reference/quick-lookup.md) | ✅ | v1.3 | 2026-12-03 |
| [recall-ledger.md](Spec/09-reference/recall-ledger.md) | ✅ | v1.0 | 2026-12-28 |
| [risk-ranking.md](Spec/09-reference/risk-ranking.md) | ✅ | v1.0 | 2026-12-20 |
| [samr-2024-index.md](Spec/09-reference/samr/samr-2024-index.md) | ✅ | v1.0 | 2026-12-13 |
| [samr-2025-index.md](Spec/09-reference/samr/samr-2025-index.md) | ✅ | v1.0 | 2026-12-13 |
| [samr-2026-02.md](Spec/09-reference/samr/samr-2026-02.md) | ✅ | v1.0 | 2026-12-10 |
| [samr-2026-04.md](Spec/09-reference/samr/samr-2026-04.md) | ✅ | v1.0 | 2026-12-12 |
| [samr-2026-05.md](Spec/09-reference/samr/samr-2026-05.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-08.md](Spec/09-reference/samr/samr-2026-08.md) | ✅ | v1.1 | 2026-12-10 |
| [samr-2026-103.md](Spec/09-reference/samr/samr-2026-103.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-111.md](Spec/09-reference/samr/samr-2026-111.md) | ✅ | v1.3 | 2026-12-10 |
| [samr-2026-116.md](Spec/09-reference/samr/samr-2026-116.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-124.md](Spec/09-reference/samr/samr-2026-124.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-136.md](Spec/09-reference/samr/samr-2026-136.md) | ✅ | v1.1 | 2026-12-10 |
| [samr-2026-141.md](Spec/09-reference/samr/samr-2026-141.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-20.md](Spec/09-reference/samr/samr-2026-20.md) | ✅ | v1.1 | 2026-12-10 |
| [samr-2026-26.md](Spec/09-reference/samr/samr-2026-26.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-30.md](Spec/09-reference/samr/samr-2026-30.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-32.md](Spec/09-reference/samr/samr-2026-32.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-40.md](Spec/09-reference/samr/samr-2026-40.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-41.md](Spec/09-reference/samr/samr-2026-41.md) | ✅ | v1.1 | 2026-12-10 |
| [samr-2026-49.md](Spec/09-reference/samr/samr-2026-49.md) | ✅ | v1.1 | 2026-12-10 |
| [samr-2026-60.md](Spec/09-reference/samr/samr-2026-60.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-70.md](Spec/09-reference/samr/samr-2026-70.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-73.md](Spec/09-reference/samr/samr-2026-73.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-81.md](Spec/09-reference/samr/samr-2026-81.md) | ✅ | v1.4 | 2026-12-10 |
| [samr-2026-84.md](Spec/09-reference/samr/samr-2026-84.md) | ✅ | v1.2 | 2026-12-10 |
| [samr-2026-92.md](Spec/09-reference/samr/samr-2026-92.md) | ✅ | v1.3 | 2026-12-10 |
| [samr-2026-index.md](Spec/09-reference/samr/samr-2026-index.md) | ✅ | v4.2 | 2026-12-12 |
| [shandong-notices.md](Spec/09-reference/shandong-notices.md) | ✅ | v1.0 | 2026-11-30 |
| [standard-audit.md](Spec/09-reference/standard-audit.md) | ✅ | v1.3 | 2026-12-10 |
| [standard-tiers.md](Spec/09-reference/standard-tiers.md) | ✅ | v1.1 | 2026-12-10 |
| [standards-watch.md](Spec/09-reference/standards-watch.md) | ✅ | v1.1 | 2026-12-03 |
| [strict-compare.md](Spec/09-reference/strict-compare.md) | ✅ | v1.0 | 2026-12-12 |
| [verdict-card.md](Spec/09-reference/verdict-card.md) | ✅ | v1.5 | 2026-12-08 |
