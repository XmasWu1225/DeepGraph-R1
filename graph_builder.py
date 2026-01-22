import networkx as nx
from pyvis.network import Network
import random

def build_visual_graph(kg_data):
    # 1. 构建 NetworkX 对象用于算法计算
    G_nx = nx.Graph()
    for edge in kg_data.get('edges', []):
        G_nx.add_edge(str(edge.get('source')), str(edge.get('target')))

    # 2. 初始化 Pro 级画布
    net = Network(height="100vh", width="100%", bgcolor="#0b0e14", font_color="#ffffff", notebook=False, directed=True)
    
    # 3. 算法：根据节点的度（连接数）动态生成属性
    degrees = dict(G_nx.degree())
    max_degree = max(degrees.values()) if degrees else 1

    existing_nodes = set()

    for node in kg_data.get('nodes', []):
        node_id = str(node.get('id', 'Unknown'))
        if node_id not in existing_nodes:
            deg = degrees.get(node_id, 1)
            # 💡 核心算法：大小随连接数指数增长
            size = 15 + (deg / max_degree) * 50 
            
            # 💡 核心算法：颜色根据重要程度自动从“科技蓝”过渡到“极光绿”
            if deg == max_degree:
                color = "#00f2ff" 
            elif deg > 1:
                color = "#70ffaf"
            else:
                color = "#4d91ff" 
            
            net.add_node(node_id, label=node_id, color=color, size=size, shadow={"enabled": True, "size": 10})
            existing_nodes.add(node_id)

    # 4. 自动补全并美化连线
    for edge in kg_data.get('edges', []):
        source, target = str(edge.get('source')), str(edge.get('target'))
        rel = edge.get('relation') or "connected"
        
        for n_id in [source, target]:
            if n_id not in existing_nodes:
                net.add_node(n_id, label=n_id, color="#4d91ff", size=15)
                existing_nodes.add(n_id)
        
        net.add_edge(source, target, label=rel, color="#3d444d", arrows="to", width=1)

    # 5. 强制开启“永动”物理引擎和自动布局
    net.set_options("""
    var options = {
      "physics": {
        "forceAtlas2Based": {
          "gravitationalConstant": -100,
          "centralGravity": 0.01,
          "springLength": 200,
          "springConstant": 0.05,
          "avoidOverlap": 1
        },
        "minVelocity": 0.7,
        "solver": "forceAtlas2Based",
        "stabilization": { "enabled": false } 
      },
      "edges": {
        "smooth": { "type": "continuous", "forceDirection": "none" }
      },
      "interaction": {
        "hover": true,
        "navigationButtons": true,
        "keyboard": true
      }
    }
    """)
    
    net.save_graph("knowledge_graph.html")
    print("🚀 终极动效版图谱已生成！")