import json
import os
from extractor import extract_knowledge_graph
from graph_builder import build_visual_graph

# 1. 准备一段更长、更硬核的文本（这样图才好看）
hardcore_text = """
DeepSeek-R1 is a reasoning model developed by DeepSeek-AI. It utilizes a Mixture-of-Experts (MoE) architecture.
The training process involves Reinforcement Learning (RL) and Group Relative Policy Optimization (GRPO).
DeepSeek-R1 competes with OpenAI o1 and Anthropic Claude 3.5. 
It uses Multi-Head Latent Attention (MLA) to optimize inference speed.
The model was trained on a massive dataset including web text, code, and mathematical proofs.
DeepSeek-R1-Distill versions are available for Llama and Qwen architectures.
Researchers found that R1 exhibits strong CoT (Chain of Thought) capabilities.
"""

# 定义保存路径
CACHE_FILE = "kg_result.json"

def main():
    # 2. 判断是否已经有抽取的缓存
    if os.path.exists(CACHE_FILE):
        print(f"📦 发现本地缓存 {CACHE_FILE}，正在加载...")
        with open(CACHE_FILE, 'r', encoding='utf-8') as f:
            kg_data = json.load(f)
    else:
        print("🧠 正在调用 DeepSeek-R1 抽取知识图谱（请耐心等待）...")
        kg_data = extract_knowledge_graph(hardcore_text)
        
        # 将结果保存为 JSON
        with open(CACHE_FILE, 'w', encoding='utf-8') as f:
            json.dump(kg_data, f, ensure_ascii=False, indent=2)
        print(f"✅ 抽取完成并已保存至 {CACHE_FILE}")

    # 3. 生成可视化图表
    print(f"🎨 正在构建可视化图谱，包含 {len(kg_data.get('nodes', []))} 个节点...")
    build_visual_graph(kg_data)

if __name__ == "__main__":
    main()