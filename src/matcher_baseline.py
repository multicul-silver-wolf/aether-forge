import json
import torch
import numpy as np
from transformers import AutoTokenizer, AutoModel
from sklearn.metrics.pairwise import cosine_similarity
import sys

# [Theory]: Baseline 0 - 使用语义向量相似度(Bi-Encoder)进行匹配判定
# [Expectation]: 能够识别关键词重合度高或语义相关的搜索结果，但在逻辑推理上可能有局限。

class MatcherBaseline:
    def __init__(self, model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"):
        print(f"正在加载模型: {model_name}...")
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModel.from_pretrained(model_name)
        
    def get_embeddings(self, texts):
        inputs = self.tokenizer(texts, padding=True, truncation=True, return_tensors="pt")
        with torch.no_grad():
            outputs = self.model(**inputs)
        # 使用 Mean Pooling
        embeddings = outputs.last_hidden_state.mean(dim=1)
        return embeddings

    def predict(self, prompt, results):
        # 将所有的 title 和 description 合并作为搜索项
        search_texts = [f"{r['title']} {r['description']}" for r in results]
        
        # 获取 embedding
        all_texts = [prompt] + search_texts
        embeddings = self.get_embeddings(all_texts)
        
        prompt_emb = embeddings[0:1]
        results_embs = embeddings[1:]
        
        # 计算余弦相似度
        scores = cosine_similarity(prompt_emb, results_embs)[0]
        
        # 获取 Top-3 相似度的均值作为判定分数
        top_k = min(3, len(scores))
        final_score = np.sort(scores)[-top_k:].mean()
        
        return float(final_score)

def run_test():
    matcher = MatcherBaseline()
    
    try:
        with open("data/test.jsonl", "r", encoding="utf-8") as f:
            for line in f:
                data = json.loads(line)
                prompt = data["prompt"]
                results = data["search_results"]
                
                score = matcher.predict(prompt, results)
                # 设定一个阈值判断 Match/Mismatch (暂时设为 0.5)
                prediction = 1 if score > 0.45 else 0
                
                print(f"\n[Prompt]: {prompt}")
                print(f"[Score]: {score:.4f} | [Pred]: {prediction} | [Label]: {data['label']}")
                if prediction == data['label']:
                    print("✅ Match Success!")
                else:
                    print("❌ Match Failed!")
                    
    except FileNotFoundError:
        print("未找到 data/test.jsonl 文件。")

if __name__ == "__main__":
    run_test()
