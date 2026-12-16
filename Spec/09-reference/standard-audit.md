# 标准号覆盖审计：哪 57 页其实没有标准可认

> 版本：v1.3｜状态：✅ 完成｜更新：2026-12-10

> 结论：**全库 453 页里，351 页至少引了一个标准号，102 页一个都没有——52 页真缺口已全部补完。** 剩下这 57 页不是"漏了"，是**本来就没有产品标准可认**：服务 33、索引 13、抵制 4、出行 3，加上空气清新剂、地漏、驱蚊、授权贴牌 4 页（结论已如实写明"没有强制产品标准"）。食品与儿童域已做到 100% 有标准号。

## 一、怎么查的

用正则扫 `Spec/**/*.md` 全部正文，匹配六类标准号前缀：`GB`、`GB/T`、`QB/T`、`FZ/T`、`NY/T`、`T/`（团体）、`Q/`（企业）。一页里出现任意一个即算"有标准号"，不区分出现在挑选标准还是点名单。

```bash
# 复现：统计各域页数与无标准号页数
python3 - <<'PY'
import re,os,collections
pat=re.compile(r'(GB(?:/T)?\s?\d{3,5}(?:\.\d+)?(?:-\d{4})?|QB/T\s?\d{3,5}(?:-\d{4})?|FZ/T\s?\d{3,5}(?:-\d{4})?|NY/T\s?\d{3,5}(?:-\d{4})?|T/[A-Z0-9]+\s?\d{3,5}(?:-\d{4})?|Q/[A-Z0-9]{2,10}\s?\d{2,6}(?:-\d{4})?)')
for dp,_,fn in os.walk('Spec'):
    for f in fn:
        if not f.endswith('.md'): continue
        p=os.path.join(dp,f)
        if not pat.findall(open(p,encoding='utf-8').read()):
            print('NO-STD', p)
PY
```

## 二、全库分布

| 域 | 页数 | 无标准号页 | 占比 | 性质 |
| ---- | ---- | ---- | ---- | ---- |
| 01 食品 | 102 | **0** | 0% | 批次 315 补齐，批次 326–335 新增 14 页均自带标准号 |
| 02 穿 | 33 | **0** | 0% | 全覆盖 |
| 03 家电／家居 | 94 | 2 | 2% | 批次 314 已补 20 页；余 2 页确认无产品标准 |
| 04 出行 | 4 | 4 | 100% | 业态正常 |
| 05 日用 | 63 | 4 | 6% | 批次 313 已补 23 页；余 2 页确认无产品标准 |
| 06 儿童 | 33 | **0** | 0% | 批次 315 补齐 |
| 07 服务 | 33 | 33 | 100% | 业态正常 |
| 08 抵制 | 4 | 4 | 100% | 业态正常 |
| 09 索引 | 87 | 55 | 63% | 索引页正常（新增 5 页通报落表页无标准号） |
| **合计** | **453** | **102** | **23%** | **真缺口 0 页** |

标准号出现频次：GB 1838 处、GB/T 461 处、QB/T 106 处、FZ/T 81 处、Q/ 34 处、NY/T 5 处、T/ 2 处。

**两个结论直接看得出来：**

1. **食品与服装域的标准纪律最好**——01 食品 95 页、02 穿 33 页、06 儿童 34 页全部零缺口。这三域的判定逻辑本来就是"认标准号"。
2. **日用域已从最差变成基本清零**：批次 312–313 补完后，57 页里只剩蚊香、授权贴牌 2 页没有标准号，且两页都写明"这个品类本来就没有产品标准"。现在无标准号最多的是 07 服务 33 页，但那是业态正常，不是缺口。

## 三、57 页"没有标准号"是正常的

| 类别 | 页数 | 为什么不写标准号 |
| ---- | ---- | ---- |
| 07 服务（33 页） | 33 | 服务没有产品标准，靠合同、三包、《消法》，硬套标准号是错的 |
| 08 抵制（4 页） | 4 | 品牌/资本问题，与产品标准无关 |
| 04 出行（3 页） | 3 | 住宿、车品以资质与合同为主 |
| 09 索引（13 页） | 13 | catalog、quick-lookup、coverage-matrix、通报落表等索引页 |
| 03 家电／05 日用（4 页） | 4 | 空气清新剂、地漏、驱蚊、授权贴牌：结论已写明无强制产品标准 |

**判定规则记下来**：一页没有标准号不一定是缺陷；要看**该品类有没有强制标准可依**。有强制标准却不写＝缺口；没有强制标准（服务、抵制、纯索引）＝正常。

## 四、16 页由企标支撑的品类（地板确实空着）

这些页引用了 `Q/` 开头企业标准，说明该品类在强制国标层面**没有对应产品标准**，靠企标＋抽检兜底：

| 页 | 品类 | 现状 |
| ---- | ---- | ---- |
| [cooking-wine](../01-food/cooking-wine.md) | 料酒 | 复合调味料，常引用 QB/T 与企标 |
| [energy-drinks](../01-food/energy-drinks.md) | 功能饮料 | 无专用强制国标，按饮料通则＋企标 |
| [plant-protein-drinks](../01-food/plant-protein-drinks.md) | 植物蛋白饮料 | GB/T 30885 为推荐性，企标常见 |
| [ham-sausage](../01-food/ham-sausage.md) | 火腿肠 | 火腿肠国标缺位，淀粉肠走 Q/ 企标 |
| [salt](../01-food/salt.md) | 食盐 | 定点＋企标 |
| [spicy-strips](../01-food/spicy-strips.md) | 辣条 | 曾长期无国标，现按调味面制品＋企标 |
| [laundry-powder](../05-daily-use/laundry-powder.md)、[detergent-liquid](../05-daily-use/detergent-liquid.md)、[daily-chemical](../05-daily-use/daily-chemical.md) | 洗涤剂 | 以 QB/T 与企标为主 |
| [baby-laundry](../06-kids/baby-laundry.md) | 婴幼儿洗衣液 | 无专用强制标准 |
| [kids-down-jacket](../06-kids/kids-down-jacket.md) | 儿童羽绒服 | 羽绒服 GB/T 为推荐性 |
| [swim-gear](../05-daily-use/swim-gear.md) | 泳具 | 部分品类无强制标准 |
| [cereal-flour](../01-food/cereal-flour.md) | 谷物粉／杂粮粉 | 无专用强制国标，按 GB 2761／2762 限量＋企标 |
| [herbal-tea](../01-food/herbal-tea.md) | 代用茶 | 无产品国标，按 GH/T 1091 推荐性＋企标 |
| [ready-to-eat-salad](../01-food/ready-to-eat-salad.md) | 即食沙拉／鲜切果蔬 | 无产品国标；武汉 87 杯土豆泥沙拉杯按企标 Q/WZBLE 0009S-2024 判菌落与大肠菌群 |
| [wet-rice-noodles](../01-food/wet-rice-noodles.md) | 湿米粉／粿条 | 有 DBS 44/012-2019，但扶绥案证明**企标不是食品安全标准**，改走《产品质量法》罚 8497.13 |

这 16 页正好是"国标只是地板"的实证样本：**地板不是空着就是推荐性的，判定只能靠企标文本与抽检记录。**

## 五、优先补页清单

**进度：批次日用 23 页已完成（批次 312 化妆品 6 页、批次 313 其余 17 页）。** 每页在"挑选标准"后加了"标准依据"小节；其中两页的结论是**没有产品标准可引**，如实写明：

| 页 | 补后的结论 |
| ---- | ---- |
| [mosquito](../05-daily-use/mosquito.md) | 归口在农药不在日用品：蚊香、电蚊液、驱蚊喷雾须有农药登记证号与生产许可证号，无证按来源不明 |
| [oem-licensed](../05-daily-use/oem-licensed.md) | 授权解决商标、标准解决安全，两件事不能互相替代；可核的只有商标注册号、SC 编号、化妆品备案号 |

**进度（批次 314）：家电 20 页已完成**，覆盖 GB 4706 系列＋CCC＋能效标识、燃气两件套（GB 16410 / GB 6932）、卫生陶瓷 GB 6952、床垫 QB/T 1952.2、室内环境 GB 50325＋GB 18580、电动自行车 GB 17761＋GB 43854。另有 2 页结论是"没有产品标准可引"，如实写明：

| 页 | 补后的结论 |
| ---- | ---- |
| [air-freshener](../03-living/air-freshener.md) | 空气清新剂无强制产品国标、无 CCC；宣称杀菌消毒即按消毒产品管理，须卫生许可与备案 |
| [drain](../03-living/drain.md) | 地漏以推荐性与行业标准为主，卫浴小五金无统一强制国标；判定看水封深度与材质实测 |

**进度（批次 315）：最后 9 页已完成，真缺口清零。**

| 页 | 补进的关键依据 |
| ---- | ---- |
| [infant-formula](../01-food/infant-formula.md) | GB 10765／GB 10767／GB 10769＋配方注册号"国食注字 YP" |
| [seasoning](../01-food/seasoning.md) | GB 2717 酱油／GB 2719 食醋／GB 2718 酱／GB 31644 复合调味料／GB 2721 食盐／GB 2720 味精 |
| [restaurant-food](../01-food/restaurant-food.md) | 经营许可项目＋GB 31654＋GB 14934 消毒餐饮具 |
| [supplements](../01-food/supplements.md) | 注册"国食健注"／备案"食健备"＋GB 17405 |
| [mixue](../01-food/mixue.md) | 门店许可＋GB 31654；如实说明"没有现制饮品产品国标" |
| [kids-bath](../06-kids/kids-bath.md) | 儿童化妆品备案＋小金盾＋GB 5296.3 |
| [toxic-textbooks](../06-kids/toxic-textbooks.md) | GB 21027 学生用品安全；材料与内容两套依据分开 |
| [study-lamp](../06-kids/study-lamp.md) | GB 7000.1＋CCC＋GB/T 9473（"护眼"的唯一可核依据） |
| [hair-clipper](../06-kids/hair-clipper.md) | GB 4706 系列＋CCC＋GB 31241 |

**原计划补页清单（已全部执行，留作依据对照）：**

**第一批：05 日用 23 页**（最该补，因为强制规范现成）

| 页 | 该补什么 |
| ---- | ---- |
| [shampoo](../05-daily-use/shampoo.md)、[body-wash](../05-daily-use/body-wash.md)、[face-cream](../05-daily-use/face-cream.md)、[sunscreen](../05-daily-use/sunscreen.md)、[mask](../05-daily-use/mask.md)、[cosmetics](../05-daily-use/cosmetics.md) | 《化妆品安全技术规范（2015 年版）》为强制依据；标签须符合 GB 5296.3（消费品使用说明·化妆品通用标签） |
| [contact-lens](../05-daily-use/contact-lens.md) | 属第三类医疗器械，按《医疗器械监督管理条例》＋注册证号验真 |
| [toothbrush](../05-daily-use/toothbrush.md) | GB 19342（牙刷）为产品标准，毛束强度与规格是硬项 |
| [charging-cable](../05-daily-use/charging-cable.md)、[phone-case](../05-daily-use/phone-case.md)、[phone-accessory](../05-daily-use/phone-accessory.md)、[apple-accessory](../05-daily-use/apple-accessory.md)、[earphones](../05-daily-use/earphones.md) | GB 4943.1（音视频、信息技术设备安全）＋GB 31241（便携式电子产品锂电池安全） |
| [hairdryer](../05-daily-use/hairdryer.md)、[garment-steamer](../05-daily-use/garment-steamer.md)、[beauty-device](../05-daily-use/beauty-device.md)、[foot-bath](../05-daily-use/foot-bath.md) | GB 4706 系列（家用和类似用途电器的安全），CCC 强制认证 |
| [gold](../05-daily-use/gold.md) | GB 11887（首饰 贵金属纯度的规定及命名方法） |
| [mosquito](../05-daily-use/mosquito.md) | 卫生杀虫剂须农药登记证号，非普通日用品 |

**第二批：03 家电／家居 20 页**

| 页 | 该补什么 |
| ---- | ---- |
| [washing-machine](../03-living/washing-machine.md)、[clothes-dryer](../03-living/clothes-dryer.md)、[pressure-cooker](../03-living/pressure-cooker.md)、[humidifier](../03-living/humidifier.md)、[hand-dryer](../03-living/hand-dryer.md)、[coffee-juicer](../03-living/coffee-juicer.md)、[floor-scrubber](../03-living/floor-scrubber.md)、[major-appliance](../03-living/major-appliance.md) | GB 4706 系列＋CCC；能效按能效标识目录 |
| [gas-appliance](../03-living/gas-appliance.md)、[gas-water-heater](../03-living/gas-water-heater.md) | 燃气类另按 GB 16410（灶具）、GB 6932（热水器），并须气源适配性检测 |
| [toilet](../03-living/toilet.md) | GB 6952（卫生陶瓷） |
| [mattress](../03-living/mattress.md) | QB/T 1952.2（弹簧软床垫） |
| [home-renovation](../03-living/home-renovation.md) | GB 50325（室内环境污染控制）＋GB 18580（人造板甲醛释放限量） |

**第三批：其余 9 页**

| 页 | 该补什么 |
| ---- | ---- |
| [infant-formula](../01-food/infant-formula.md) | GB 10765（婴儿配方食品）、GB 10767（较大婴儿和幼儿配方食品）——**这是本清单里最该立刻补的一页**，婴配是配方注册＋强制国标双约束的品类 |
| [seasoning](../01-food/seasoning.md) | 酱油 GB 2717、食醋 GB 2719、酱 GB 2718 |
| [restaurant-food](../01-food/restaurant-food.md) | GB 31654（餐饮服务通用卫生规范） |
| [supplements](../01-food/supplements.md) | 保健食品须"蓝帽子"＋GB 17405（保健食品良好生产规范） |
| [study-lamp](../06-kids/study-lamp.md) | GB 7000.1 系列＋GB/T 9473（读写作业台灯性能） |
| [toxic-textbooks](../06-kids/toxic-textbooks.md) | GB 21027（学生用品的安全通用要求） |
| [kids-bath](../06-kids/kids-bath.md)、[hair-clipper](../06-kids/hair-clipper.md) | 化妆品规范／GB 4706 系列 |
| [mixue](../01-food/mixue.md) | 现制饮品按 GB 31654 与门店许可，无产品标准 |

> 表中"该补什么"是**拟引依据**，落页前仍需逐条核到标准全称与现行版本（版本号见 [standards-watch](standards-watch.md)）。

## 六、这张表不能回答什么

- **不判断标准号写得对不对。** 本审计只统计"有没有出现标准号"，不校验编号真伪、版本新旧、是否已废止。写错号与没写号，在这一页里都是"有"。
- **不代表写了标准号就合规。** 有标准号但结论仍按厂商口径写的页，不在本表覆盖范围。
- **不评估判例质量。** 52 页真缺口是按"该品类有无强制标准可依"人工判定的，分界线有主观成分。

## 资料来源

- 数据来源：本仓库自检正则脚本（本页第一节给出可复现命令），扫描对象为 `Spec/**/*.md` 全部 453 页（已排除 `Spec/09-reference/evidence-backlog.md` 这一非页面文件；统计口径与 `scripts/status.py` 一致）
- [国家标准全文公开系统（现行 GB／GB/T 全文查询）](https://openstd.samr.gov.cn/bzgk/gb/)
- [全国标准信息公共服务平台（含 QB/T、FZ/T、NY/T 行业标准检索）](https://std.samr.gov.cn/)
- [企业标准信息公共服务平台（Q/ 企标自我声明公开查询）](https://www.cpbz.gov.cn/)
- [标准档位判定页（六档阶梯与底线档三条件）](standard-tiers.md)
- [境内外限量差异汇总（第六节：指标体系缺位与三步选标准）](gap-summary.md)