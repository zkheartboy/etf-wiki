# Directory Structure

职责：定义各目录的语义边界。

## Core Layers

- `raw/`：原始资料，只读
- `wiki/`：LLM 维护的知识页面
- `schema/`：规则、流程、模板和示例

## Support Layers

- `ops/`：日志、lint、review、状态、脚本入口
- `exports/`：派生产物

## Rules

- 不要把原始资料写入 `wiki/`
- 不要把知识综合直接写回 `raw/`
- 不要把导出产物当作未审查事实源
