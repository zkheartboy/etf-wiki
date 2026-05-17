# ETF拯救世界 Wiki 知识库

这是一个基于E大（ETF拯救世界）投资思想构建的本地知识库，包含2893篇来源文章、214个主题页、136个实体页和67个综合页，总计**3319页**内容。

---

## 知识库结构

```
wiki/
├── sources/          # 来源层 - 2893篇E大原文（微博、文章、问答）
├── topics/           # 主题层 - 214个投资概念主题页
├── entities/         # 实体层 - 136个人物/指数/基金/产品实体页
├── syntheses/        # 综合层 - 67个策略/体系综述页
├── glossaries/       # 术语层 - 投资术语定义
├── indexes/          # 索引层 - 知识库索引
└── templates/        # 模板层 - 页面创建模板
```

---

## 如何使用本Wiki

### 方式一：本地浏览（推荐）

1. **克隆仓库**
   ```bash
   git clone https://github.com/zkheartboy/etf-wiki.git
   cd etf-wiki
   ```

2. **使用Markdown编辑器打开**
   - VS Code + Markdown插件
   - Obsidian（推荐，支持双向链接）
   - Typora

3. **浏览路径**
   - 从 `wiki/indexes/index.md` 开始
   - 通过 `[[topics/xxx]]` 链接跳转
   - 使用搜索功能查找关键词

### 方式二：配合LLM使用

将wiki目录作为上下文提供给Claude/Cursor等AI助手：

```
请基于 wiki/sources/ 和 wiki/topics/ 的内容，
分析E大对[某个投资概念]的观点。
```

### 方式三：查询特定内容

| 查询类型 | 推荐路径 |
|---------|---------|
| E大原文 | `wiki/sources/` |
| 投资概念 | `wiki/topics/` |
| 人物/产品 | `wiki/entities/` |
| 策略体系 | `wiki/syntheses/` |

---

## 核心主题速览

### 投资理念
- [[topics/value-investing]] - 价值投资
- [[topics/long-term-investing]] - 长期投资
- [[topics/compound-interest]] - 复利效应
- [[topics/investment-philosophy]] - 投资哲学

### 策略方法
- [[topics/dca-strategy]] - 定投策略
- [[topics/grid-trading]] - 网格交易
- [[topics/asset-allocation]] - 资产配置
- [[topics/valuation-system]] - 估值体系

### 市场分析
- [[topics/bull-bear-cycle]] - 牛熊周期
- [[topics/market-sentiment]] - 市场情绪
- [[topics/technical-analysis]] - 技术分析
- [[topics/fundamental-analysis]] - 基本面分析

### 心理建设
- [[topics/investment-psychology]] - 投资心理
- [[topics/fear-greed]] - 恐惧与贪婪
- [[topics/risk-management]] - 风险管理

---

## 常用工作流

### 1. 查询E大观点
```
1. 在 wiki/sources/ 搜索关键词
2. 找到相关原文
3. 查看关联的 topics/entities 页面
4. 综合形成答案
```

### 2. 研究投资策略
```
1. 查看 wiki/syntheses/ 中的策略综述
2. 阅读关联的 topics/ 主题页
3. 参考 sources/ 中的原文案例
4. 形成自己的理解
```

### 3. 验证投资概念
```
1. 在 wiki/topics/ 查找概念定义
2. 查看E大的核心观点
3. 阅读相关引用原文
4. 确认概念在E大体系中的位置
```

---

## 页面格式说明

所有wiki页面使用统一的YAML frontmatter格式：

```yaml
---
title: 页面标题
type: topic|entity|synthesis|source
status: completed
created: 2025-01-13
updated: 2025-01-13
tags: [标签1, 标签2]
---
```

链接格式：`[[topics/xxx]]`、`[[entities/xxx]]`、`[[syntheses/xxx]]`、`[[sources/xxx]]`

---

## 贡献与更新

本知识库基于E大公开发言整理，仅供学习交流使用。

如需更新内容：
1. 修改相关markdown文件
2. 提交git commit
3. 推送到GitHub

```bash
git add -A
git commit -m "更新说明"
git push origin main
```

---

## 免责声明

本知识库内容整理自E大（ETF拯救世界）公开发言，仅供学习交流使用，不构成投资建议。投资有风险，入市需谨慎。

---

*知识库版本: v1.0*  
*最后更新: 2025-01-13*  
*总计页面: 3319页*
