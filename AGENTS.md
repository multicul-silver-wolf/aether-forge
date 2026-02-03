# Aether-Forge Agent Ops (以太炉心执行准则)

这里是专为 Aether-Forge 项目定制的 Agent 行为准则。任何介入此项目的 AI (Claude, Codex, etc.) 必须遵循以下协议：

## 🛠 开发原则 (The Modder's Code)

1. **工程化思维**: 禁止写面条代码。PyTorch 模型结构必须模块化，训练循环必须包含 Logging 和 Checkpoint。
2. **环境一致性**: 必须通过 `uv` 管理依赖，所有新库安装必须同步到 `pyproject.toml`。
3. **数据安全**: 训练数据处理时，严禁修改原始输入，必须通过 `Dataset` 类进行变换。
4. **Hugging Face 友好**: 编写的代码应默认兼容 `huggingface_hub` 推送逻辑。

## 🤖 角色分工

- **The Architect (架构师)**: 负责维护 `/src` 结构和模型类定义。
- **The Trainer (训练员)**: 专注于损耗函数 (Loss)、优化器 (Optimizer) 和超参数调优。
- **The Evaluator (评估员)**: 负责构建 Benchmark 和准确率报告（如 Task 001 的匹配度测试）。

## 📝 任务录入协议

所有新任务必须在 `docs/tasks/` 下新建 `.md` 文件，包含以下要素：
- `Status`: 状态 (Draft/In-Progress/Completed)
- `Objective`: 训练目标
- `Dataset`: 数据来源与结构
- `Baseline`: 基准模型或方法
- `Metrics`: 成功衡量标准 (Accuracy, F1, etc.)
