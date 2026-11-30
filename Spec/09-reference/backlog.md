# 覆盖地图与待办（无方向时按此自跑）

> 用法：用户没点名时，不要问，直接从下面 **P0 第一条未完成项**开始跑；跑完把状态改成 ✅ 并写提交 hash。
> 优先级公式：**风险**（入口 / 贴身 / 儿童 / 带电 / 大额预付）× **证据可得**（有国抽、召回、判决）× **使用频次**。

## 一、现状（已有 55 页，强项与空白）

- 强：食品（奶粉、牛肉、奶茶、预制菜、盒马/七鲜/山姆）、服装（耐克/李宁/优衣库/H&M/波司登/七匹狼/校服）、家纺（罗莱/富安娜/水星/蚕丝被十余家）、儿童（服装/羽绒服/保温杯/湿巾/学习桌/小学）、服务（预付跑路/商场/课程/会员）。
- 空：**家电与 3C、厨房与食材基础、玩具文具、出行硬件、保健与医美、装修材料**——这六块基本没有专表。

## 二、P0 缺口（先做这 10 个）

| # | 专题 | 文件 | 为什么排前面 | 状态 |
| - | ---- | ---- | ---- | ---- |
| 1 | 儿童安全座椅 | `Spec/06-kids/safety-seat.md` | 3C 强制，召回高发，出事致命 | 🟡 已补 4 条（Joolz/Bugaboo/Evenflo/2018 电商） |
| 2 | 婴儿推车 | `Spec/06-kids/stroller.md` | 同上 | 📄 骨架 |
| 3 | 儿童玩具（磁力珠/水晶泥/激光笔） | `Spec/06-kids/toys.md` | 误吞、硼砂、灼伤 | 📄 骨架 |
| 4 | 婴儿纸尿裤 | `Spec/06-kids/diapers.md` | 贴身、菌落/渗漏 | 📄 骨架 |
| 5 | 学生文具/书包/书皮 | `Spec/06-kids/school-supplies.md` | 塑化剂、窒息 | 📄 骨架 |
| 6 | 护眼台灯 | `Spec/06-kids/study-lamp.md` | 频闪/照度/蓝光 | 📄 骨架 |
| 7 | 充电宝/锂电池 | `Spec/05-daily-use/power-bank.md` | CCC 强制、热失控 | 📄 骨架 |
| 8 | 燃气灶/燃气热水器 | `Spec/03-living/gas-appliance.md` | 熄火保护、直排机 | 📄 骨架 |
| 9 | 家用净水器 | `Spec/03-living/water-purifier.md` | 涉水批件、菌落 | 📄 骨架 |
| 10 | 保健品/维生素/益生菌 | `Spec/01-food/supplements.md` | 非法添加、坑老 | 📄 骨架 |
| 11 | 宠物食品 | `Spec/01-food/pet-food.md` | 毒素、标签虚标 | 📄 骨架 |

## 三、P1 缺口（P0 跑完后接）

| 分组 | 专题与文件 | 状态 |
| ------ | ---- | ---- |
| 厨房与入口 | 食用油 `Spec/01-food/cooking-oil.md`；大米 `rice.md`；酱油 `soy-sauce.md`；蜂蜜 `honey.md`；月饼粽子包装 `mooncake-packaging.md` | 📄 骨架 |
| 家电 | 空气炸锅 `Spec/03-living/air-fryer.md`；电饭煲/压力锅 `rice-cooker.md`；取暖器 `heater.md`；加湿器 `humidifier.md` | 📄 骨架 |
| 日化延伸 | 洗手液/消毒液 `Spec/05-daily-use/hand-wash.md`；防晒 `sunscreen.md`；面膜 `mask.md`；儿童牙膏 `kids-toothpaste.md` | 📄 骨架 |
| 出行硬件 | 头盔 `Spec/03-living/helmet.md`；儿童泳圈 `swim-ring.md`；滑板车/平衡车 `scooter.md` | 📄 骨架 |
| 居家材料 | 板材/涂料 `Spec/03-living/board-paint.md`；床垫 `mattress.md`；瓷砖/石材 `tile.md`；智能门锁 `smart-lock.md` | 📄 骨架 |

## 四、P2 服务类

搬家/家政/维修（啄木鸟式乱收费）、婚介、私教、医美（械字号与资质）、口腔种植、月子中心、研学营地、宠物医院。

## 五、无方向时的固定跑法

状态标记：📄 骨架（有判断清单、无点名）→ 🟡 部分点名 → ✅ 完成（≥3 个点名主体＋官方来源＋提交 hash）。


1. 读本页 → 取 P0 第一条 ⬜
2. 按 `official-sources.md` 的顺序检索，拿到 ≥3 个**点名主体**＋官方来源
3. 建表 → README 加行 → 链接校验 → commit
4. 顺手复核 1 张最旧的表，补 2026 年新名单（只加不删）
5. 本页状态改 ✅，写提交 hash
6. 回复：新表结论＋点名 3–5 条＋“本轮补了哪张旧表”＋待推送数

## 六、建表门槛（防止凑数）

- 一页至少 **3 个点名主体**，且每个都有官方来源（处罚决定书/召回/国抽/判决）；
- 只有媒体线索、没有官方点名的，**不单独建表**，记到对应行业页的“线索”段；
- 查不到就写“未检索到官方点名”，不编、不拿数量凑。

## 七、P2 服务类进度（2026-11-30）

| 专题 | 文件 | 状态 |
| ---- | ---- | ---- |
| 家庭维修/家政上门 | `Spec/07-services/home-repair.md` | 🟡 v0.7（啄木鸟点名，其余为投诉汇总） |
| 婚介/婚恋平台 | `Spec/07-services/marriage-agency.md` | 🟡 v0.7（五部门专项整治＋上海示范合同、个案未点名机构） |
| 月子中心 | `Spec/07-services/postpartum-center.md` | ✅ v1.0（禧宝汇、爱家母婴） |
| 医美 | `Spec/07-services/medical-aesthetic.md` | ✅ v1.0（婕熹卡、七和、臻丽荟、定边） |
| 口腔/种植牙 | `Spec/07-services/dental.md` | ✅ v1.0（鑫洁、芽哩、兆博、美富） |
| 私教/健身预付 | `Spec/07-services/gym.md` | ✅ v1.0（女王普拉提、健时光、沁扬、也有一颗球、迈欧） |
| 研学营地 | `Spec/07-services/study-tour.md` | ✅ v1.0（文旅部 14 起案例） |
| 宠物医院 | `Spec/07-services/pet-hospital.md` | ✅ v1.0（康淇、大唐、乌托邦、齐聚、立德） |
| 装修/全屋定制 | `Spec/07-services/renovation.md` | ✅ v1.0（极邦、积木家、欧派经销商、国美易装） |
| 搬家/货运上门 | `Spec/07-services/moving.md` | ✅ v1.0（苏州强迫交易案、南京系列警情） |
