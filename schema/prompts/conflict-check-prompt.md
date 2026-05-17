# Conflict Check Prompt

用途：检查多个来源之间是否存在冲突。

## Prompt Skeleton

请比较指定来源页、主题页或综合页，识别：

1. 明确冲突的断言
2. 可能只是定义不同造成的表面冲突
3. 哪些点需要人工 review
4. 哪些页面需要更新

若无法裁定，请输出到 `ops/review/`，不要强行统一结论。
