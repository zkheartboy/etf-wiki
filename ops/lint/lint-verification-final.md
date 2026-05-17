# Wiki知识库最终Lint验证报告

**验证时间**: 2026-05-12  
**检查范围**: /sessions/6a01db8f27777dd587dfce34/workspace/wiki  
**总文件数**: 3019

---

## 验证结果总览

| 检查项目 | 问题数量 | 状态 |
|---------|---------|------|
| 1. 断链检查 | 10,627 | 未通过 |
| 2. Frontmatter完整性 | 23 | 未通过 |
| 3. Status值规范性 | 0 | 通过 |
| 4. 日期格式 | 0 | 通过 |
| 5. Source Basis待补充 | 11 | 未通过 |
| **总计** | **10,661** | **未通过** |

---

## 详细检查结果

### 1. 断链数量 (Broken Wikilinks)

**问题数量**: 10,627 个断链引用

**主要断链目标统计**:

| 目标链接 | 引用次数 | 类型 |
|---------|---------|------|
| [[topics/etf-investment-strategy]] | 1,355 | Topic缺失 |
| [[topics/index-fund-guide]] | 1,150 | Topic缺失 |
| [[topics/market-analysis]] | 544 | Topic缺失 |
| [[topics/valuation-system]] | 453 | Topic缺失 |
| [[topics/small-mid-cap]] | 440 | Topic缺失 |
| [[topics/bull-market]] | 403 | Topic缺失 |
| [[topics/investment-psychology]] | 398 | Topic缺失 |
| [[topics/risk-management]] | 315 | Topic缺失 |
| [[topics/stock-research]] | 298 | Topic缺失 |
| [[topics/bear-market]] | 294 | Topic缺失 |
| [[topics/value-investing]] | 224 | Topic缺失 |
| [[topics/asset-allocation]] | 223 | Topic缺失 |
| [[topics/a-share]] | 222 | Topic缺失 |
| [[topics/stock-investment]] | 203 | Topic缺失 |
| [[topics/industry-analysis]] | 189 | Topic缺失 |
| [[topics/dca-strategy]] | 183 | Topic缺失 |
| [[entities/etf-saver]] | 173 | Entity缺失 |
| [[topics/hk-us-stock]] | 165 | Topic缺失 |
| [[topics/pe-ratio]] | 164 | Topic缺失 |
| [[topics/bond-investment]] | 164 | Topic缺失 |
| [[entities/shen-qian]] | 163 | Entity缺失 |
| [[entities/chinaetfs]] | 152 | Entity缺失 |
| [[topics/macro-economy]] | 145 | Topic缺失 |
| [[topics/fund-investment]] | 142 | Topic缺失 |
| [[topics/growth-stock]] | 129 | Topic缺失 |
| [[topics/position-management]] | 126 | Topic缺失 |
| [[topics/buy-signal]] | 122 | Topic缺失 |
| [[topics/stop-profit]] | 120 | Topic缺失 |
| [[topics/medicine-sector]] | 119 | Topic缺失 |
| [[topics/return-rate]] | 115 | Topic缺失 |
| [[topics/fear-greed]] | 108 | Topic缺失 |
| [[topics/consumer-sector]] | 108 | Topic缺失 |
| [[topics/sector-investment]] | 105 | Topic缺失 |
| [[topics/grid-trading]] | 97 | Topic缺失 |
| [[topics/floating-loss]] | 97 | Topic缺失 |
| [[topics/long-term-investing]] | 92 | Topic缺失 |
| [[topics/tech-sector]] | 90 | Topic缺失 |
| [[topics/dividend]] | 89 | Topic缺失 |
| [[entities/e-da]] | 84 | Entity缺失 |
| [[topics/floating-profit]] | 82 | Topic缺失 |
| [[topics/volatility]] | 71 | Topic缺失 |
| [[topics/china-concept]] | 65 | Topic缺失 |
| [[topics/gold-investment]] | 61 | Topic缺失 |
| [[topics/pb-ratio]] | 57 | Topic缺失 |
| [[topics/convertible-bond]] | 56 | Topic缺失 |
| [[topics/market-cycle]] | 56 | Topic缺失 |
| [[entities/meng-yan]] | 53 | Entity缺失 |
| [[topics/blue-chip]] | 53 | Topic缺失 |
| [[entities/warren-buffett]] | 43 | Entity缺失 |
| [[topics/swing-trading]] | 41 | Topic缺失 |
| [[topics/structured-fund]] | 33 | Topic缺失 |
| [[topics/financial-analysis]] | 24 | Topic缺失 |
| [[entities/walter-schloss]] | 14 | Entity缺失 |
| [[topics/real-estate]] | 14 | Topic缺失 |
| [[topics/bull-bear-cycle]] | 12 | Topic缺失 |
| [[topics/ipo-strategy]] | 11 | Topic缺失 |
| [[entities/gz-300]] | 9 | Entity缺失 |
| [[entities/sse-50]] | 9 | Entity缺失 |
| [[topics/arbitrage-strategy]] | 9 | Topic缺失 |
| [[topics/dca]] | 7 | Topic缺失 |
| [[topics/market-sentiment]] | 7 | Topic缺失 |
| [[entities/chinext]] | 6 | Entity缺失 |
| [[entities/zz-500]] | 5 | Entity缺失 |
| [[topics/bond-fund]] | 5 | Topic缺失 |
| [[entities/fengshengshuiqi]] | 4 | Entity缺失 |
| [[entities/sse-composite]] | 4 | Entity缺失 |
| [[entities/changying-plan]] | 3 | Entity缺失 |
| [[entities/etf-plan]] | 3 | Entity缺失 |
| [[entities/hsi]] | 3 | Entity缺失 |
| [[entities/csi-300]] | 3 | Entity缺失 |
| [[entities/csi-500]] | 3 | Entity缺失 |
| [[entities/plan-150]] | 2 | Entity缺失 |
| [[entities/plan-s]] | 2 | Entity缺失 |
| [[entities/diamond-bottom]] | 2 | Entity缺失 |
| [[entities/qieman]] | 2 | Entity缺失 |
| [[entities/xueqiu]] | 2 | Entity缺失 |
| [[topics/investment-mindset]] | 2 | Topic缺失 |
| [[wikilink]] | 1 | 无效链接 |
| [[topics/qdii-investing]] | 1 | Topic缺失 |
| [[topics/bond-investing]] | 1 | Topic缺失 |
| [[topics/sector-investing]] | 1 | Topic缺失 |
| [[entities/jianlajiguanjun]] | 1 | Entity缺失 |
| [[entities/buyi-shusheng]] | 1 | Entity缺失 |
| [[entities/benjamin-graham]] | 1 | Entity缺失 |
| [[entities/charlie-munger]] | 1 | Entity缺失 |
| [[entities/huabao-oil-gas]] | 1 | Entity缺失 |
| [[entities/xingquan-herun]] | 1 | Entity缺失 |
| [[entities/structured-fund-a]] | 1 | Entity缺失 |
| [[entities/oil-gas]] | 1 | Entity缺失 |
| [[entities/changjiang-power]] | 1 | Entity缺失 |
| [[entities/haitian-flavouring]] | 1 | Entity缺失 |
| [[entities/dahua]] | 1 | Entity缺失 |
| [[entities/sp500]] | 1 | Entity缺失 |
| [[entities/financial-sector]] | 1 | Entity缺失 |
| [[entities/dividend-investing]] | 1 | Entity缺失 |
| [[entities/meituan]] | 1 | Entity缺失 |
| [[entities/tencent]] | 1 | Entity缺失 |
| [[entities/meta]] | 1 | Entity缺失 |
| [[indexes/sources-index]] | 1 | Index缺失 |
| [[indexes/topics-index]] | 1 | Index缺失 |
| [[indexes/entities-index]] | 1 | Index缺失 |
| [[indexes/syntheses-index]] | 1 | Index缺失 |
| [[indexes/glossaries-index]] | 1 | Index缺失 |

**分析**: 断链问题主要集中在 topics 和 entities 目录下的概念文件缺失。这些链接在 source 文件中被引用，但对应的实际文件不存在。

---

### 2. Frontmatter完整性

**问题数量**: 23 个问题

#### 2.1 缺少Frontmatter (1个文件)
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/sources_processing_report.md`

#### 2.2 YAML解析错误 (2个文件)
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/sources/2022-07-28-youmeng-you-pengyou.md` - title字段引号未闭合
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/sources/2022-08-28-zhaixia-mianju.md` - title字段引号未闭合

#### 2.3 缺少必需字段 'created' (10个文件)
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/validation-report-final.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/glossaries/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/queries/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/timelines/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/sources/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/syntheses/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/entities/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/topics/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/indexes/index.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/indexes/queries-index.md`

#### 2.4 缺少必需字段 'updated' (10个文件)
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/validation-report-final.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/glossaries/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/queries/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/timelines/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/sources/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/syntheses/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/entities/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/topics/README.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/indexes/index.md`
- `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/indexes/queries-index.md`

**分析**: 主要是 README.md 和 index.md 等目录索引文件缺少 frontmatter，以及2个 source 文件存在 YAML 语法错误。

---

### 3. Status值规范性

**问题数量**: 0

**有效Status值统计**:
- `complete`: 3,016 个文件

所有文件的 status 值均在有效范围内 (draft, review, complete, archived)。

**状态**: 通过

---

### 4. 日期格式

**问题数量**: 0

所有文件的 `created` 和 `updated` 字段格式均为有效的 `YYYY-MM-DD` 格式。

**状态**: 通过

---

### 5. Source Basis待补充

**问题数量**: 11 个文件

以下 topic/entity/synthesis 类型的文件缺少 Source Basis 部分：

#### Entity 文件 (8个):
1. `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/entities/charlie-munger.md`
2. `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/entities/tencent.md`
3. `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/entities/haitian-flavouring.md`
4. `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/entities/meta.md`
5. `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/entities/benjamin-graham.md`
6. `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/entities/changjiang-power.md`
7. `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/entities/dahua.md`
8. `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/entities/meituan.md`

#### Topic 文件 (3个):
1. `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/topics/qdii-investing.md`
2. `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/topics/sector-investing.md`
3. `/sessions/6a01db8f27777dd587dfce34/workspace/wiki/topics/bond-investing.md`

**分析**: 这些文件需要补充 Source Basis 章节，以说明内容的知识来源。

---

## 文件类型分布

| 类型 | 数量 |
|-----|------|
| source | 2,900 |
| topic | 58 |
| entity | 41 |
| synthesis | 7 |
| index | 5 |
| glossary | 2 |
| query | 1 |
| timeline | 1 |
| report | 1 |

---

## 结论

### 是否达到零问题状态: **否**

### 剩余问题汇总:

1. **断链问题 (10,627个)**: 大量 wikilink 引用了不存在的 topics 和 entities 文件
2. **Frontmatter不完整 (23个)**: 
   - 1个文件完全缺少 frontmatter
   - 2个文件存在 YAML 解析错误
   - 10个文件缺少 created 字段
   - 10个文件缺少 updated 字段
3. **Source Basis 缺失 (11个)**: 11个 topic/entity 文件缺少 Source Basis 章节

### 建议修复优先级:

1. **高优先级**: 修复 2 个 YAML 解析错误的 source 文件
2. **中优先级**: 为 README/index 文件添加完整的 frontmatter
3. **低优先级**: 为 11 个文件补充 Source Basis 章节
4. **可选**: 根据实际需要创建缺失的 topics 和 entities 文件，或清理无效的 wikilink

---

*报告生成时间: 2026-05-12*  
*检查脚本: /sessions/6a01db8f27777dd587dfce34/workspace/ops/lint/lint_checker.py*
