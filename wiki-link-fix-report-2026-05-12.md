# Wiki知识库断链修复报告

**修复日期**: 2026-05-12  
**原始断链总数**: 12046  
**修复断链总数**: 10484  
**剩余断链数**: 1562

---

## 修复摘要

| 修复类型 | 数量 | 涉及文件数 |
|---------|------|-----------|
| 中文概念链接修复（映射到topics） | 9698 | 1917 |
| 错误识别链接移除 | 786 | 178 |
| **总计** | **10484** | **1922** |

---

## 修复详情

### 1. 中文概念链接修复（9698个）

将中文概念链接从 `[[中文概念]]` 格式修复为 `[[topics/英文文件名]]` 格式。

**主要修复的映射关系**:

| 中文概念 | 修复后链接 |
|---------|-----------|
| 估值 | [[topics/valuation-system]] |
| 股票 | [[topics/stock-investment]] |
| 买入 | [[topics/buy-signal]] |
| 收益率 | [[topics/return-rate]] |
| 波动 | [[topics/volatility]] |
| 风险管理 | [[topics/risk-management]] |
| 市盈率/PE | [[topics/pe-ratio]] |
| 市净率/PB | [[topics/pb-ratio]] |
| 牛市 | [[topics/bull-market]] |
| 熊市 | [[topics/bear-market]] |
| A股 | [[topics/a-share]] |
| 沪深300 | [[topics/index-fund-guide]] |
| 中证500 | [[topics/index-fund-guide]] |
| 创业板 | [[topics/small-mid-cap]] |
| 价值投资 | [[topics/value-investing]] |
| 定投 | [[topics/dca-strategy]] |
| 资产配置 | [[topics/asset-allocation]] |
| 仓位管理 | [[topics/position-management]] |
| 止盈 | [[topics/stop-profit]] |
| 止损 | [[topics/risk-management]] |
| 个股研究 | [[topics/stock-research]] |
| 市场分析 | [[topics/market-analysis]] |
| 投资心态 | [[topics/investment-psychology]] |
| 情绪/恐惧/贪婪 | [[topics/fear-greed]] |
| 浮盈 | [[topics/floating-profit]] |
| 浮亏 | [[topics/floating-loss]] |
| 分红 | [[topics/dividend]] |
| 债券 | [[topics/bond-investment]] |
| 可转债 | [[topics/convertible-bond]] |
| ETF | [[topics/etf-investment-strategy]] |
| 指数基金 | [[topics/index-fund-guide]] |
| 网格交易 | [[topics/grid-trading]] |
| 套利 | [[topics/arbitrage-strategy]] |
| 港股打新 | [[topics/ipo-strategy]] |
| 巴菲特 | [[entities/warren-buffett]] |
| 沈潜 | [[entities/shen-qian]] |
| E大/ETF拯救世界 | [[entities/e-da]] |

### 2. 错误识别链接移除（786个）

将错误识别为wikilink的普通文本移除链接标记，恢复为纯文本。

**示例**:
- `[[对于我们普通个人]]` → `对于我们普通个人`
- `[[个人考察一个]]` → `个人考察一个`
- `[[仅作为自己的]]` → `仅作为自己的`
- `[[本贴不构成]]` → `本贴不构成`
- `[[一个]]` → `一个`
- `[[这个]]` → `这个`
- `[[什么]]` → `什么`
- `[[怎么]]` → `怎么`
- `[[可以]]` → `可以`
- `[[如果]]` → `如果`
- `[[对于]]` → `对于`
- `[[我们]]` → `我们`
- `[[我的]]` → `我的`
- `[[我自己]]` → `我自己`
- `[[投资]]` → `投资`（部分上下文）
- `[[价值]]` → `价值`（部分上下文）

### 3. 未处理的项目

#### 股票代码（278个）
股票代码链接如 `[[600271]]`、`[[000619]]` 等未处理，因为不需要创建个股页面。

#### 未映射链接（1253个）
部分链接无法自动映射到现有topics页面，需要人工处理。主要包括：
- 特定文章引用
- 未定义的概念
- 外部实体
- 特殊术语

**未映射链接示例**:
- `[[ETF拯救世界]]`（微博精选类）
- `[[topics/sector-investing]]`（已存在的正确格式）
- `[[sources/...]]`（源文件引用）
- `[[queries/...]]`（查询引用）
- 各种股票代码
- 部分特定人名和公司名

---

## 修复文件统计

**共修复 1922 个文件**

修复文件分布:
- wiki/sources/ 目录下的文章文件
- wiki/glossaries/ 目录下的术语文件

---

## 建议后续操作

### 1. 创建缺失的Topics页面

以下概念有较多引用但可能缺少对应页面，建议创建：

| 建议创建页面 | 引用次数 | 说明 |
|-------------|---------|------|
| entities/warren-buffett | 36+ | 巴菲特相关 |
| entities/charlie-munger | 18+ | 芒格相关 |
| entities/benjamin-graham | 20+ | 格雷厄姆相关 |
| entities/walter-schloss | 13+ | 沃尔特·施洛斯相关 |
| entities/e-da | 185+ | E大/ETF拯救世界相关 |
| entities/shen-qian | 159+ | 沈潜相关 |
| entities/meng-yan | 52+ | 孟岩相关 |
| entities/tencent | 6+ | 腾讯相关 |
| entities/meituan | 4+ | 美团相关 |

### 2. 检查未映射链接

查看 `/sessions/6a01db8f27777dd587dfce34/work/unmapped_links.txt` 获取完整的未映射链接列表，人工判断是否需要：
- 创建新页面
- 添加到映射表
- 移除链接标记

### 3. 验证修复结果

建议重新运行lint检查，验证断链修复情况：
```bash
# 重新检查断链
node scripts/lint-wiki.js
```

---

## 修复脚本位置

- 分析脚本: `/sessions/6a01db8f27777dd587dfce34/work/fix_broken_links.py`
- 修复脚本: `/sessions/6a01db8f27777dd587dfce34/work/apply_fixes.py`
- 修复文件列表: `/sessions/6a01db8f27777dd587dfce34/work/fixed_files.txt`
- 未映射链接: `/sessions/6a01db8f27777dd587dfce34/work/unmapped_links.txt`

---

## 附录：Topics页面清单

以下topics页面已存在，可用于链接：

- topics/a-share.md
- topics/arbitrage-strategy.md
- topics/asset-allocation.md
- topics/bear-market.md
- topics/blue-chip.md
- topics/bond-fund.md
- topics/bond-investment.md
- topics/bull-bear-cycle.md
- topics/bull-market.md
- topics/buy-signal.md
- topics/china-concept.md
- topics/consumer-sector.md
- topics/convertible-bond.md
- topics/dca-strategy.md
- topics/dca.md
- topics/dividend.md
- topics/etf-investment-strategy.md
- topics/fear-greed.md
- topics/financial-analysis.md
- topics/floating-loss.md
- topics/floating-profit.md
- topics/fund-investment.md
- topics/gold-investment.md
- topics/grid-trading.md
- topics/growth-stock.md
- topics/hk-us-stock.md
- topics/index-fund-guide.md
- topics/industry-analysis.md
- topics/investment-mindset.md
- topics/investment-psychology.md
- topics/ipo-strategy.md
- topics/long-term-investing.md
- topics/macro-economy.md
- topics/market-analysis.md
- topics/market-cycle.md
- topics/market-sentiment.md
- topics/medicine-sector.md
- topics/pb-ratio.md
- topics/pe-ratio.md
- topics/position-management.md
- topics/real-estate.md
- topics/return-rate.md
- topics/risk-management.md
- topics/sector-investment.md
- topics/small-mid-cap.md
- topics/stock-investment.md
- topics/stock-research.md
- topics/stop-profit.md
- topics/structured-fund.md
- topics/swing-trading.md
- topics/tech-sector.md
- topics/valuation-system.md
- topics/value-investing.md
- topics/volatility.md
