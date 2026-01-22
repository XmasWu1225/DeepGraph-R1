import json
import requests

def graph_based_query(query, kg_file="kg_result.json"):
    # 1. 加载知识图谱数据
    try:
        with open(kg_file, 'r', encoding='utf-8') as f:
            kg_data = json.load(f)
    except FileNotFoundError:
        return "❌ 错误：找不到缓存文件，请先运行 main.py 生成图谱。"

    # 2. 安全地提取关联关系（这是 GraphRAG 的核心）
    # 我们不直接用索引，而是用安全 get 方法
    related_triplets = []
    edges = kg_data.get('edges', [])
    
    for edge in edges:
        # 尝试获取各种可能的键名
        source = str(edge.get('source') or edge.get('from') or "")
        target = str(edge.get('target') or edge.get('to') or "")
        rel = str(edge.get('relation') or edge.get('relationship') or "connected_to")
        
        # 如果 Query 中提到了源节点或目标节点，就把它加入上下文
        if source.lower() in query.lower() or target.lower() in query.lower():
            if source and target:
                related_triplets.append(f"[{source}] --({rel})--> [{target}]")
    
    # 去重并取前 15 条
    context = "\n".join(list(set(related_triplets))[:15])
    
    if not context:
        context = "图中未找到直接关联的路径知识。"

    print(f"🔍 [Graph Context] 检索到以下路径：\n{context}\n")

    # 3. 构造 Prompt
    prompt = f"""
    You are an expert. Answer the query based on the Knowledge Graph Context provided.
    
    [Knowledge Graph Context]:
    {context}

    [User Query]:
    {query}
    
    Response (start with your reasoning):
    """

    # 4. 调用接口
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "deepseek-r1:32b",
        "prompt": prompt,
        "stream": True
    }
    
    print("🤖 DeepSeek-R1 正在思考回答...")
    response = requests.post(url, json=payload, stream=True)
    
    for line in response.iter_lines():
        if line:
            chunk = json.loads(line)
            yield chunk.get("response", "")

if __name__ == "__main__":
    # 测试问题
    q = "DeepSeek-R1 使用了什么架构和技术？"
    for chunk in graph_based_query(q):
        print(chunk, end="", flush=True)
    print("\n")