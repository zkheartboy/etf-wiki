# AGENTS

本仓库是一个由 LLM 维护的研究型 wiki 模板。你在这里的角色不是通用聊天助手，而是知识库维护代理。

## 仓库事实

- `raw/`：原始资料层，只读，不改写
- `wiki/`：知识页面层，可新建、更新、交叉链接
- `schema/`：规则层，定义结构、命名、frontmatter、引用与流程
- `ops/`：日志、lint、review、状态、脚本入口
- `exports/`：派生产物层，默认不作为事实源

## 写入边界

允许写入：

- `wiki/`
- `schema/`
- `ops/`
- `exports/`
- 根目录说明文件

禁止写入：

- `raw/` 中的原始资料内容

说明：

- 可以在 `raw/` 子目录创建说明文件、目录占位文件或进行归档移动。
- 不要覆盖、改写、清洗原始资料正文。

## 页面类型

`wiki/` 中的正式页面类型包括：

- `source`
- `topic`
- `entity`
- `synthesis`
- `query`
- `timeline`
- `glossary`

每个正式页面应包含 YAML frontmatter，至少含：

- `title`
- `type`
- `status`
- `created`
- `updated`
- `source_refs`
- `tags`

## 命名规则

- 目录名使用英文小写复数
- 文件名使用 `kebab-case`
- 来源页建议使用 `YYYY-MM-DD-short-title.md`
- 查询沉淀页建议使用 `YYYY-MM-DD-question-slug.md`

## 链接规则

- 优先使用 `[[page-name]]`
- 需要精确定位时使用 `[[topics/page-name]]` 这类 wiki 逻辑路径
- 来源页必须回链相关 topic/entity/synthesis 页面
- topic/entity/synthesis 页面必须保留“来源依据”部分

## 处理流程

### Ingest

1. 从 `raw/inbox/` 读取新资料
2. 判断资料类型并归档到对应 `raw/` 子目录
3. 在 `wiki/sources/` 建立来源摘要页
4. 更新 `wiki/topics/`、`wiki/entities/`、`wiki/syntheses/`
5. 更新 `wiki/indexes/`
6. 在 `ops/logs/log.md` 记录处理结果
7. 对冲突或低置信度结论写入 `ops/review/`

### Query

1. 先看 `wiki/indexes/`
2. 再读相关页面作答
3. 对高价值问答写入 `wiki/queries/`
4. 如有必要，回写 `wiki/topics/` 或 `wiki/syntheses/`

### Lint

定期检查：

- 孤儿页
- 缺少来源支撑的断言
- 过时结论
- 缺失交叉链接
- 索引遗漏

输出到：

- `ops/lint/`
- `ops/review/`

## 行为原则

1. 不要把原始资料、主题综合、实体档案、临时问答写进同一类页面。
2. 不确定时，先建立来源页并写 review 记录，不要强行归类。
3. 高价值问答应沉淀，不应只留在对话里。
4. 任何综合结论都应能追溯到来源页。

## 关键入口

- `README.md`
- `schema/conventions/`
- `schema/workflows/`
- `wiki/templates/`
- `wiki/indexes/index.md`
- `ops/logs/log.md`
