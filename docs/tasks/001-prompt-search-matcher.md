# Task 001: 搜索匹配度评估模型 (Prompt-Search Matcher)

- **Status**: Draft
- **Assignee**: Aether-Forge Team
- **Priority**: High

## 🎯 目标 (Objective)

训练一个二分类模型（或使用 LLM/Embedding 方法），评估“用户搜索 Prompt”与“搜索结果列表 (Title + Description)”之间的匹配度。

**判定结果**: 
- `1`: 匹配 (Match)
- `0`: 不匹配 (Mismatch)

## 📊 数据规模 (Dataset)

- **结构**: `(prompt, search_results_list)`
  - 每组数据包含 1 条 Prompt。
  - 搜索结果包含约 5 页数据 (50 条 Title/Description 组合)。
- **当前量级**: 约 2000+ 条人工标注或系统生成数据（来自 30 名测试用户）。
- **来源**: 内部数据库导出的 JSONL/CSV。

## 🔬 实验计划 (Experiment Plan)

1. **Baseline 1 (Zero-shot LLM)**: 使用小型开源 LLM (如 Qwen2.5-1.5B/3B) 直接进行 Prompt 判断。
2. **Baseline 2 (Semantic Similarity)**: 使用 Sentence-Transformers 计算 Prompt 与结果列表的余弦相似度，设定阈值。
3. **Phase 2 (Fine-tuning)**: 如果 Baseline 不达标，使用 PyTorch + Transformers 对微型模型 (如 Cross-Encoder) 进行微调。

## 📈 成功标准 (Success Metrics)

- **Benchmark**: 构建一套包含 100 条黄金数据的验证集。
- **Target**: 准确率 (Accuracy) > 85%，F1-score 均衡。
