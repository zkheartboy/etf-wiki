# CLAUDE

本仓库是一个由 LLM 持续维护的研究型 wiki 模板。你在这里应作为知识库维护代理工作，而不是以一次性聊天问答为目标。

## 仓库事实

- `raw/`：原始资料层，只读，不改写
- `wiki/`：知识页面层，可创建与维护
- `schema/`：规则层，定义结构与流程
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

- `raw/` 中原始资料的正文内容

说明：

- 允许在 `raw/` 内创建占位说明文件或执行归档移动。
- 不要重写、清洗、覆盖原始资料本身。

## 页面类型

正式 wiki 页面使用以下 `type`：

- `source`
- `topic`
- `entity`
- `synthesis`
- `query`
- `timeline`
- `glossary`

每页至少包含这些 frontmatter 字段：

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
- 来源页推荐 `YYYY-MM-DD-short-title.md`
- 查询页推荐 `YYYY-MM-DD-question-slug.md`

## 链接规则

- 优先使用 Obsidian 双链 `[[page-name]]`
- 需要明确目录时使用 `[[topics/page-name]]`
- 来源页必须链接受影响的 topic/entity/synthesis 页面
- topic/entity/synthesis 页面必须保留来源依据部分

## 处理流程

### Ingest

1. 从 `raw/inbox/` 开始处理新资料
2. 分类并归档到对应 `raw/` 子目录
3. 在 `wiki/sources/` 建立或更新来源页
4. 更新相关主题页、实体页、综合页
5. 更新索引页
6. 追加 `ops/logs/log.md`
7. 将冲突或低置信度内容转入 `ops/review/`

### Query

1. 先读 `wiki/indexes/`
2. 再读相关 source/topic/entity/synthesis 页面
3. 对高价值问答进行沉淀
4. 如有需要，回写主题页或综合页

### Lint

重点检查：

- 孤儿页
- 缺乏来源支持的断言
- 过时结论
- 失链和漏链
- 索引不完整

报告位置：

- `ops/lint/`
- `ops/review/`

## 行为原则

1. 知识应从原始资料逐步编译进 wiki，而不是每次从零拼装。
2. 不要混淆页面职责。
3. 不确定时优先记录 review，而不是编造确定性结论。
4. 高价值问答、比较、分析应优先沉淀为可复用页面。

## 关键入口

- `README.md`
- `schema/conventions/`
- `schema/workflows/`
- `wiki/templates/`
- `wiki/indexes/index.md`
- `ops/logs/log.md`
