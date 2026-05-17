# LLM Wiki Template

这是一个面向通用研究场景的本地知识库模板，基于 [`kaparthy_llm_wiki.md`](./kaparthy_llm_wiki.md) 的思路构建，目标是让 Claude、Codex 等 LLM 以一致规则维护一个持续生长的 Markdown wiki。

## 核心思想

仓库分为三层：

- `raw/`：原始资料层，作为 source of truth，只读不改写
- `wiki/`：结构化知识层，由 LLM 维护摘要、主题页、实体页和综合页
- `schema/`：规则层，定义命名、frontmatter、链接和工作流

同时补充两层辅助结构：

- `ops/`：日志、lint、review、状态和脚本入口
- `exports/`：报告、表格、幻灯片、图像等派生产物

## 顶层结构

```text
raw/       原始资料
wiki/      知识页面
schema/    规则与流程
ops/       运营与维护
exports/   派生产物
```

## 常用工作流

### Ingest

1. 把新资料放入 `raw/inbox/`
2. 读取资料并归档到合适的 `raw/` 子目录
3. 在 `wiki/sources/` 创建来源摘要页
4. 更新相关 `wiki/topics/`、`wiki/entities/`、`wiki/syntheses/`
5. 更新 `wiki/indexes/`
6. 在 `ops/logs/log.md` 追加记录
7. 如有争议或低置信度内容，记录到 `ops/review/`

### Query

1. 先读 `wiki/indexes/` 定位相关页面
2. 再读 topic/entity/source/synthesis 页面进行回答
3. 对高价值问答，沉淀到 `wiki/queries/`
4. 若回答改变整体理解，同步更新相关主题页或综合页

### Lint

定期检查：

- 孤儿页
- 失效链接
- 缺少来源支撑的断言
- 已过时但未更新的结论
- 多次出现但尚未建页的重要概念

## 目录约束

- `raw/` 是只读层，LLM 不应改写原始资料。
- `wiki/` 是可维护层，允许增删改 markdown 页面。
- `schema/` 是规则层，变更要谨慎，避免频繁漂移。
- `exports/` 默认不作为事实源，除非回填到 `wiki/`。

## 入口文件

- [`AGENTS.md`](./AGENTS.md)：面向 Codex 的仓库级规则入口
- [`CLAUDE.md`](./CLAUDE.md)：面向 Claude 的仓库级规则入口

两者共享同一套仓库真相，只在表述上做最小差异。

## 重要文件

- `wiki/indexes/index.md`：知识库总索引
- `ops/logs/log.md`：按时间追加的操作日志
- `schema/workflows/ingest.md`：资料入库流程
- `schema/workflows/query.md`：基于 wiki 的问答流程
- `schema/workflows/lint.md`：知识库健康检查流程
- `schema/workflows/review.md`：人工复核流程

## 当前范围

这是模板仓库的第一版，当前只提供：

- 目录结构
- 规则文档
- 页面模板
- 示例页面
- 索引与日志骨架

真实知识内容应在 ingest 第一批资料时再开始生成。
