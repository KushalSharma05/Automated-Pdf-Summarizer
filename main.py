import fitz  # PyMuPDF
import ollama
import json
import csv
import re
from multiprocessing import Pool

# --------------------
# CONFIG
# --------------------
PDF_FILE = r"E:\kushal\tendor_pdf_extractor_Ashoka\FINAL__RFB_CONTRACTORS_ENDE__without_Employer_Requirements_22_07_2025(2).pdf"
KEYWORDS = [
    "Project:",
    "RFB No:",
    "Tender Method",
    "Contract Type",
    "Type of submission",
    "Employer:",
    "Project Funding",
    "Borrower",
    "Construction Period",
    "Defects Notification Period",
    "Technical Proposal"
]
CONTEXT_WINDOW = 250  # characters of context around each keyword
CORES = 4  # Force 8 processes

# --------------------
# PDF Context Extractor
# --------------------
def get_context_for_keyword(pdf_path, keyword, context_window=200):
    """
    Extracts a text snippet of length `context_window` characters 
    around each occurrence of the keyword in the PDF.
    """
    doc = fitz.open(pdf_path)
    matches = []
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text()
        lower_text = text.lower()
        lower_keyword = keyword.lower()
        idx = 0
        while True:
            idx = lower_text.find(lower_keyword, idx)
            if idx == -1:
                break
            start = max(0, idx - context_window)
            end = min(len(text), idx + len(keyword) + context_window)
            snippet = text[start:end].strip()
            if snippet not in matches:
                matches.append(snippet)
            idx += len(keyword)
    return "\n".join(matches)

# --------------------
# Prompt Generator
# --------------------
def generate_prompt(keyword, context):
    return f"""
You are a highly accurate data extractor specialized in extracting information for the keyword: '{keyword}'.

Instructions:
- Read the provided text carefully.
- Find the exact value that matches the meaning of '{keyword}'.
- Return ONLY a JSON object like: {{"{keyword}": "Extracted Value"}}
- If not found, return: {{"{keyword}": "N/A"}}

Text:
{context}
"""

# --------------------
# LLM JSON Response Parser
# --------------------
def parse_llm_json(raw_response, keyword):
    """
    Safely parses the LLM's response into a Python dict.
    If JSON is invalid, attempts recovery.
    If recovery fails, returns {keyword: "N/A"}.
    """
    if not raw_response.strip():
        return {keyword: "N/A"}

    # 1️⃣ Direct parse
    try:
        return json.loads(raw_response)
    except json.JSONDecodeError:
        pass

    # 2️⃣ Extract JSON-like block
    try:
        match = re.search(r"\{.*\}", raw_response, re.DOTALL)
        if match:
            candidate = match.group(0)
            return json.loads(candidate)
    except Exception:
        pass

    # 3️⃣ Cleanup common issues
    try:
        cleaned = raw_response.replace("'", '"')
        cleaned = re.sub(r",\s*}", "}", cleaned)
        cleaned = re.sub(r",\s*\]", "]", cleaned)
        return json.loads(cleaned)
    except Exception:
        pass

    # 4️⃣ Fallback
    return {keyword: "N/A"}

# --------------------
# Worker for one process
# --------------------
def process_single_keyword(keyword):
    print(f"🔍 Processing keyword: {keyword}")
    context = get_context_for_keyword(PDF_FILE, keyword, CONTEXT_WINDOW)

    if not context.strip():
        print(f"⚠️ No context found for '{keyword}'")
        return {keyword: "N/A"}

    prompt = generate_prompt(keyword, context)

    try:
        # Ollama call per process
        response = ollama.chat(model="mistral", messages=[{"role": "user", "content": prompt}])
        raw = response["message"]["content"].strip()

        # Use robust JSON parser
        data = parse_llm_json(raw, keyword)
        return data

    except Exception as e:
        print(f"❌ Error for '{keyword}': {e}")
        return {keyword: "N/A"}

# --------------------
# Main execution
# --------------------
if __name__ == "__main__":
    print(f"🚀 Starting multiprocessing with {CORES} processes...")
    with Pool(processes=CORES) as pool:
        results_list = pool.map(process_single_keyword, KEYWORDS)

    # Merge results
    final_results = {}
    for res in results_list:
        final_results.update(res)

    # Save JSON
    with open("extracted_results.json", "w", encoding="utf-8") as f_json:
        json.dump(final_results, f_json, indent=4, ensure_ascii=False)
    print("✅ Results saved to JSON: extracted_results.json")

    # Save CSV
    with open("extracted_results.csv", "w", newline="", encoding="utf-8") as f_csv:
        writer = csv.writer(f_csv)
        writer.writerow(["Keyword", "Extracted Value"])
        for k, v in final_results.items():
            writer.writerow([k, v])
    print("✅ Results saved to CSV: extracted_results.csv")

    # Preview
    print("\n📊 Final Extracted Results:")
    for k, v in final_results.items():
        print(f"{k}: {v}")


import fitz  # PyMuPDF
import ollama
import json
import csv
import re
from multiprocessing import Pool

# --------------------
# CONFIG
# --------------------
PDF_FILE = r"E:\kushal\tendor_pdf_extractor_Ashoka\FINAL__RFB_CONTRACTORS_ENDE__without_Employer_Requirements_22_07_2025(2).pdf"
KEYWORDS = [
    "Project:",
    "RFB No:",
    "Tender Method",
    "Contract Type",
    "Type of submission",
    "Employer:",
    "Project Funding",
    "Borrower",
    "Construction Period",
    "Defects Notification Period",
    "Technical Proposal"
]
CONTEXT_WINDOW = 250  # characters of context around each keyword
CORES = 4  # Force 8 processes

# --------------------
# PDF Context Extractor
# --------------------
def get_context_for_keyword(pdf_path, keyword, context_window=200):
    """
    Extracts a text snippet of length `context_window` characters 
    around each occurrence of the keyword in the PDF.
    """
    doc = fitz.open(pdf_path)
    matches = []
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text()
        lower_text = text.lower()
        lower_keyword = keyword.lower()
        idx = 0
        while True:
            idx = lower_text.find(lower_keyword, idx)
            if idx == -1:
                break
            start = max(0, idx - context_window)
            end = min(len(text), idx + len(keyword) + context_window)
            snippet = text[start:end].strip()
            if snippet not in matches:
                matches.append(snippet)
            idx += len(keyword)
    return "\n".join(matches)

# --------------------
# Prompt Generator
# --------------------
def generate_prompt(keyword, context):
    return f"""
You are a highly accurate data extractor specialized in extracting information for the keyword: '{keyword}'.

Instructions:
- Read the provided text carefully.
- Find the exact value that matches the meaning of '{keyword}'.
- Return ONLY a JSON object like: {{"{keyword}": "Extracted Value"}}
- If not found, return: {{"{keyword}": "N/A"}}

Text:
{context}
"""

# --------------------
# LLM JSON Response Parser
# --------------------
def parse_llm_json(raw_response, keyword):
    """
    Safely parses the LLM's response into a Python dict.
    If JSON is invalid, attempts recovery.
    If recovery fails, returns {keyword: "N/A"}.
    """
    if not raw_response.strip():
        return {keyword: "N/A"}

    # 1️⃣ Direct parse
    try:
        return json.loads(raw_response)
    except json.JSONDecodeError:
        pass

    # 2️⃣ Extract JSON-like block
    try:
        match = re.search(r"\{.*\}", raw_response, re.DOTALL)
        if match:
            candidate = match.group(0)
            return json.loads(candidate)
    except Exception:
        pass

    # 3️⃣ Cleanup common issues
    try:
        cleaned = raw_response.replace("'", '"')
        cleaned = re.sub(r",\s*}", "}", cleaned)
        cleaned = re.sub(r",\s*\]", "]", cleaned)
        return json.loads(cleaned)
    except Exception:
        pass

    # 4️⃣ Fallback
    return {keyword: "N/A"}

# --------------------
# Worker for one process
# --------------------
def process_single_keyword(keyword):
    print(f"🔍 Processing keyword: {keyword}")
    context = get_context_for_keyword(PDF_FILE, keyword, CONTEXT_WINDOW)

    if not context.strip():
        print(f"⚠️ No context found for '{keyword}'")
        return {keyword: "N/A"}

    prompt = generate_prompt(keyword, context)

    try:
        # Ollama call per process
        response = ollama.chat(model="mistral", messages=[{"role": "user", "content": prompt}])
        raw = response["message"]["content"].strip()

        # Use robust JSON parser
        data = parse_llm_json(raw, keyword)
        return data

    except Exception as e:
        print(f"❌ Error for '{keyword}': {e}")
        return {keyword: "N/A"}

# --------------------
# Main execution
# --------------------
if __name__ == "__main__":
    print(f"🚀 Starting multiprocessing with {CORES} processes...")
    with Pool(processes=CORES) as pool:
        results_list = pool.map(process_single_keyword, KEYWORDS)

    # Merge results
    final_results = {}
    for res in results_list:
        final_results.update(res)

    # Save JSON
    with open("extracted_results.json", "w", encoding="utf-8") as f_json:
        json.dump(final_results, f_json, indent=4, ensure_ascii=False)
    print("✅ Results saved to JSON: extracted_results.json")

    # Save CSV
    with open("extracted_results.csv", "w", newline="", encoding="utf-8") as f_csv:
        writer = csv.writer(f_csv)
        writer.writerow(["Keyword", "Extracted Value"])
        for k, v in final_results.items():
            writer.writerow([k, v])
    print("✅ Results saved to CSV: extracted_results.csv")

    # Preview
    print("\n📊 Final Extracted Results:")
    for k, v in final_results.items():
        print(f"{k}: {v}")
