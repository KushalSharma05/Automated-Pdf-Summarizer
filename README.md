# 📄 Tender PDF Keyword Extractor (with Ollama + PyMuPDF)

This project extracts **structured data** (Project info, RFB No, Tender Method, Employer, etc.) from unstructured **Tender PDF documents**.  
It uses **PyMuPDF** for text extraction and **Ollama (Mistral LLM)** for intelligent parsing into **JSON + CSV**.  
Supports **multiprocessing** for speed on multi-core CPUs. 🚀


## ✨ Features
- 🔍 Extracts **context snippets** around predefined keywords.
- 🤖 Uses **Ollama (Mistral)** to parse values into structured JSON.
- ⚡ Runs **parallel processes** for faster extraction.
- 📂 Exports results into **JSON & CSV**.
- 🛡️ Robust JSON parser with error recovery.



## 🛠️ Tech Stack
- [PyMuPDF (`fitz`)](https://pymupdf.readthedocs.io/) – PDF text extraction
- [Ollama](https://ollama.ai/) – Local LLM inference (Mistral)
- [Python Multiprocessing](https://docs.python.org/3/library/multiprocessing.html) – parallel keyword processing

