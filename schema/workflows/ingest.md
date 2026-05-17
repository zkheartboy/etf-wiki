# Ingest Workflow

职责：定义新资料进入知识库的标准处理流程。

## Input

- `raw/inbox/` 中的新资料

## Output

- 归档后的原始资料
- `wiki/sources/` 中的来源摘要页
- 更新后的 topic/entity/synthesis 页面
- 更新后的索引页
- `ops/logs/log.md` 新记录
- 必要时的 `ops/review/` 记录

## 处理流程

1. 从 `raw/inbox/` 读取新资料。
2. 判断资料类型并归档到合适的 `raw/` 子目录。
3. 在 `wiki/sources/` 创建或更新来源摘要页。
4. 提取相关主题、实体、争议点和证据。
5. 更新相关 `wiki/topics/`、`wiki/entities/`、`wiki/syntheses/`。
6. 更新 `wiki/indexes/`。
7. 在 `ops/logs/log.md` 追加处理记录。
8. 若存在低置信度结论或来源冲突，写入 `ops/review/`。

## 禁止事项

- 不要改写 `raw/` 中的原始资料正文。
- 不要跳过来源页直接修改主题页。
- 不要在证据不足时写出确定性结论。
