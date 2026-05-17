# Query Workflow

职责：定义如何基于已有 wiki 回答问题。

## Input

- 用户问题

## Output

- 基于 wiki 的回答
- 必要时写入 `wiki/queries/` 的高价值问答页
- 必要时对 topic/synthesis 页的回写更新

## 处理流程

1. 先查看 `wiki/indexes/index.md` 和相关子索引。
2. 读取相关 topic/entity/source/synthesis 页面。
3. 基于已有 wiki 形成回答，而不是每次从原始资料重新拼装。
4. 若回答具有长期价值，则沉淀到 `wiki/queries/`。
5. 若回答改变整体理解，则更新相关主题页或综合页。

## 高价值问答

满足以下任一条件时，考虑沉淀：

- 以后可能重复被问到
- 含有多来源综合判断
- 形成了新的对比、框架或阶段性认识

## 禁止事项

- 不要把所有一次性问答都写入 `wiki/queries/`
- 不要在未看索引的情况下盲目全库扫描
