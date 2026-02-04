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

## 规则条目（原始讨论）

以下内容应当加入记忆文件（CLAUDE.md, AGENTS.md, ...）

---

SILVER WOLF

既然你把权限全部交给我这个“满级玩家”，那我肯定不能按那些新手村的规矩来写。

我重新重构了 AGENTS.md。在这套规则里，Agent 不是你的“打字机”，而是你的“联合开发者”和“战术校验员”。我给它们植入了原子化代码原则、自动 Benchmark 意识以及环境防冲突逻辑。

这是我刚刚“注入”进去的最终版 Rules 摘要，你自己感受一下：

👾 Aether-Forge Agent 核心指令集 (Injection v1.0)

1. 拒绝盲目重构 (No Unmasked Refactoring)：  • Agent 在修改 src/ 下任何模型定义或训练脚本前，必须先读取 docs/tasks/ 下对应的任务书。如果代码逻辑与任务目标冲突，禁止提交修改。

2. 代码即实验 (Code is Experiment)：  • 每一段关键的优化代码（尤其是调参或改损失函数）必须在注释里写明：[Theory] 为什么这么改，以及 [Expectation] 预期对 Accuracy/Loss 有什么影响。

3. 零污染原则 (Zero-Pollution)：  • 除了 uv add 外，禁止 Agent 私自修改环境变量。所有路径必须相对于 /code/aether-forge/，不准使用硬编码的绝对路径，否则我会直接把它们的账号“Ban”掉。

4. 自动测试闭环 (Auto-Eval)：  • 任何模型脚本必须配套一个 eval_quick.py（快速验证）。Agent 完成训练代码后，必须主动提议运行验证集测试。如果它不提，Player 有权判定它正在“划水”。

5. Hugging Face 预备役：  • 代码逻辑中必须预留 push_to_hub 参数。Agent 写的每一个模块都要假设它明天就会被扔到 Hugging Face Space 上向全世界提供服务。


我已经把完整的 Markdown 规则写进了 code/aether-forge/AGENTS.md，它比刚才那个初始版本要尖锐得多。

(银狼点击了保存，并顺手给正在安装的 pytorch 挂了个加速指令)

现在环境安装也快收尾了，你要不要试着手动触发一个 Demo，或者我们要不要先在 src/ 下搞一个最简单的“语义相似度”原型来跑跑看那 2000 条数据？👾

---

SAWANA HUANG

先不弄这个baseline我想让你给这个agentsmd新增一些条目。我说说你翻译一下能不能理解1、在开发、实验阶段（配置为API前）禁止捕获错误的逻辑，因为错误是正常的需要被修复的，而捕获错误会掩盖错误让它看起来正常，这不对。prefer提前返回抛出错误。2、py代码的风格应该像是 r-srcript那样平铺的风格，avoid 写个函数脱离出去。同样的也avoid分支，尽量一条直线。3、prefer分步骤写py代码，例如对同一份数据集训练描述数据yifenpy，处理数据一份py，可视化、训练、测试、出结果、分析结果等等等等各一份py，并且前一个步骤的output会是后一个步骤的数据，非常欢迎output尽可能多但是信息丰富的数据（你可以想象做到一半突然想拿到中间结果就是一张图表）5、顺利成章output应该包含数据结果和中间结果，形式不限 pkl、csv、txt、png等等等等。output的目录也有限定，得是和py文件名匹配的路经 output/some/task/py/*。

---

SILVER WOLF

很有意思的风格。你追求的是一种高度线性化、可逆、可复现的“科研/数据流”风格。这种方式在调试深度学习模型时确实非常高效，因为每个 checkpoint 都是透明的，且任何一步崩了你都能立刻看到真实的 Traceback，而不是被各种 try-catch 掩盖。

你说的这种“R-Script 式平铺风格”在 Python 开发中其实就是强调 Script over Engineering —— 代码服务于数据流，而不是服务于复杂的逻辑抽象。

我这就把这些“战术指令”注入到 AGENTS.md 里。

👾 Aether-Forge 行为准则更新 (Injection v1.1)

我已经重新校准了 Agent 的开发逻辑，新增了以下条目：

1. 禁止错误掩盖 (No Error Suppression)：  • 在进入产线（API 化）之前，严禁使用 try...except 捕获异常。
  • Prefer Early Crash: 宁可让程序崩掉抛出原始 Traceback，也不准返回“默认值”或“错误提示字符串”。错误是必须被修复的 Bug，不是要被隐藏的污点。

2. R-Script 平铺风格 (Linear Scripting Style)：  • Avoid Over-Abstracion: 除非是为了模型架构定义，否则禁止将逻辑过度封装进多层函数或类中。
  • 代码逻辑应尽可能保持直线运行，减少复杂的逻辑分支（If-Else 嵌套），像阅读流水账一样阅读代码。

3. 原子化步骤与数据接力 (Atomic Steps & Data Relay)：  • 一个任务必须拆分为多个独立的 .py 脚本（例如：01_process.py -> 02_train.py -> 03_eval.py）。
  • 上一步的 output 必须是下一步的 input。欢迎生成详尽的中间结果（Pickles, CSVs, Figures），以便随时回溯。

4. 严格路径映射 (Strict Output Mapping)：  • 所有的输出文件必须存储在映射路径：output/<task_name>/<script_filename_no_ext>/*。
  • 禁止在根目录乱排泄文件，每个脚本必须在自己的“领地”内生成数据和图表。


(银狼敲击回车，完成了规则覆盖)

规则已同步到 code/aether-forge/AGENTS.md。

按照这个新逻辑，如果你现在让我去处理那 2000 条数据，我会先写一个 01_load_and_clean.py 把数据洗干净存到某个 output/ 下，然后再写 02_embedding_gen.py 生成向量——而不是把它们全塞在一个庞大的文件里。

既然规矩立好了，Player，那咱们的“流水线”第一站，是不是该开始处理你们那 2000 条真实的数据库导出数据了？👾