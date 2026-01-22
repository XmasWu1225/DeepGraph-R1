import json
import requests

def extract_knowledge_graph(text):
    prompt = f"""
    You are a Knowledge Graph expert. Extract entities and their relationships from the text below.
    Return the result ONLY as a JSON object with "nodes" and "edges" lists.
    - Nodes: {{ "id": "entity_name", "type": "category" }}
    - Edges: {{ "source": "entity_a", "target": "entity_b", "relation": "how_they_relate" }}

    TEXT:
    {text}
    """
    

    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "deepseek-r1:32b", 
        "prompt": prompt,
        "stream": False,
        "format": "json" 
    }
    
    response = requests.post(url, json=payload)
    result = response.json()
    return json.loads(result['response'])
# Test
if __name__ == "__main__":
    sample_text = "DeepSeek-R1 was developed by DeepSeek-AI. It uses a reasoning mechanism similar to OpenAI's o1 model."
    kg = extract_knowledge_graph(sample_text)
    print(json.dumps(kg, indent=2))