# 🕸️ DeepGraph-R1: Instant Local GraphRAG 🧠

[![GitHub Stars](https://img.shields.io/github/stars/XmasWu1225/DeepGraph-R1?style=social)](https://github.com/XmasWu1225/DeepGraph-R1)
[![DeepSeek-R1](https://img.shields.io/badge/Model-DeepSeek--R1-blue?logo=deepseek)](https://www.deepseek.com/)
[![License-MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)

**Build a high-performance Knowledge Graph and run GraphRAG locally in seconds. Powered by DeepSeek-R1's reasoning capabilities.**

[简体中文](./README_CN.md) | [English](./README.md)

---

## 🌟 Why DeepGraph-R1?

Traditional Vector RAG (RAG) often fails to capture **complex logical relationships** across documents. **DeepGraph-R1** transforms unstructured text into a structured, interactive knowledge network.

- **🚀 Zero-Configuration**: No Neo4j or complex DB required. Run 100% locally with Ollama.
- **🎨 Dynamic Visualization**: Physics-powered, neon-themed interactive graph.
- **🧠 Reasoning-driven Extraction**: Uses DeepSeek-R1 to extract deep-level triplets (Entities & Relations).
- **🔎 Graph-Augmented QA**: Not just searching text, but navigating the **reasoning paths**.

---

## 🎥 Visual Demo
![Knowledge Graph Preview](./assets/demo.gif)
> *Interactive nodes and edges with real-time physics simulation.*

---

## 🛠️ Quick Start

### 1. Prerequisite
- [Ollama](https://ollama.com) installed.
- Pull DeepSeek-R1: `ollama pull deepseek-r1:32b`

### 2. Run
```bash
git clone https://github.com/XmasWu1225/DeepGraph-R1
cd DeepGraph-R1
pip install -r requirements.txt

# Step 1: Generate Graph from text
python main.py

# Step 2: Query using GraphRAG logic
python graph_rag.py
```

---

## 📊 Comparison: RAG vs. GraphRAG
| Feature | Traditional RAG | DeepGraph-R1 |
| :--- | :--- | :--- |
| **Data Unit** | Text Chunks | Entities & Relationships |
| **Intelligence** | Keyword/Semantic Search | Logical Path Traversal |
| **Visualization** | None | Interactive Pro Graph |
| **Logic Recovery** | Hard | Native |

---

## ⭐ Star History
If this hard-core project inspires you, please give us a **Star**! 

[![Star History Chart](https://api.star-history.com/svg?repos=XmasWu1225/DeepGraph-R1&type=Date)](https://star-history.com/#XmasWu1225/DeepGraph-R1&Date)

---
**Author**: AllenWu (AI Algorithm Engineer)  
**License**: MIT. Built with ❤️ for the AI community.