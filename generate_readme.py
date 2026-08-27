import json
import os
import sys

def main():
    json_path = sys.argv[1] if len(sys.argv) > 1 else "repos.json"
    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found")
        sys.exit(1)

    with open(json_path, "r", encoding="utf-8") as f:
        repos = json.load(f)

    ai_repos = []
    systems_repos = []
    algo_repos = []
    project_repos = []
    book_repos = []

    ignored_names = {".github"}

    descriptions_override = {
        "Autopilot-Notes": "自動駕駛深入筆記（BEV 感知、Transformer、ADAS、CVPR 前沿、大模型與端到端架構解析）",
        "rust-note": "Rust 程式語言系統級程式設計與學習筆記",
        "The-C-Book": "經典 C 語言技術手冊與語言底層機制深度解析",
        "cii": "C 語言介面與實現（C Interfaces and Implementations - 高品質可複用 C 模組設計實踐）",
        "awesome-python": "精選優質 Python 框架、常用函式庫與開發工具資源導航",
        "LeetCodeAnimation": "用動畫生動視覺化呈現 LeetCode 演算法解題思路與資料結構變化",
        "algorithm-visualizer": "互動式演算法線上視覺化與動態執行平台",
        "leetcode": "經典 LeetCode 演算法題目解析與高效能程式碼實作",
        "build-your-own-x": "從零開始動手打造經典技術（作業系統、編譯器、資料庫、網頁伺服器等）",
        "project-based-learning": "精選專案導向程式開發教學與實戰指南清單",
        "Android_5.0_ViewDemo": "Android 核心視圖元件與 Material Design 特性範例實踐",
        "ebook": "經典計算機科學、演算法與軟體架構精選電子文獻封存",
        "books": "軟體開發與工程實踐常用經典書籍文獻",
        "book": "計算機技術與程式設計核心書籍資源",
        "HEU_KMS_Activator": "常用系統環境工具備份",
    }

    for r in repos:
        name = r.get("name", "")
        desc = descriptions_override.get(name, r.get("description") or "")
        url = r.get("url", f"https://github.com/blake-books/{name}")

        if name in ignored_names:
            continue

        item = {
            "name": name,
            "desc": desc,
            "url": url,
        }

        name_lower = name.lower()
        if "autopilot" in name_lower:
            ai_repos.append(item)
        elif "rust" in name_lower or "c-book" in name_lower or name == "cii" or "python" in name_lower:
            systems_repos.append(item)
        elif "leetcode" in name_lower or "algo" in name_lower:
            algo_repos.append(item)
        elif "build" in name_lower or "project" in name_lower or "android" in name_lower:
            project_repos.append(item)
        else:
            book_repos.append(item)

    ai_repos.sort(key=lambda x: x["name"])
    systems_repos.sort(key=lambda x: x["name"])
    algo_repos.sort(key=lambda x: x["name"])
    project_repos.sort(key=lambda x: x["name"])
    book_repos.sort(key=lambda x: x["name"])

    lines = [
        "# blake-books",
        "",
        "歡迎來到 **blake-books** 技術學習與知識庫空間 📚。這裡收錄了 **自動駕駛與 AI 前沿筆記**、**系統級語言（C / Rust / Python）深入實現**、**演算法與資料結構視覺化**、**動手造輪子專案實戰** 以及 **計算機科學經典書籍文獻**。",
        "",
        "---",
        "",
        "## 🚗 自動駕駛、AI 與前沿技術（Autopilot, AI & Deep Learning）",
        "",
        "| 知識庫 / 儲存庫 | 內容簡介 |",
        "| :--- | :--- |"
    ]

    for r in ai_repos:
        lines.append(f"| [**{r['name']}**]({r['url']}) | {r['desc']} |")

    if systems_repos:
        lines.extend([
            "",
            "---",
            "",
            "## 💻 系統級程式語言與底層架構（Systems Programming & Languages）",
            "",
            "| 專案 / 儲存庫 | 內容簡介 |",
            "| :--- | :--- |"
        ])
        for r in systems_repos:
            lines.append(f"| [**{r['name']}**]({r['url']}) | {r['desc']} |")

    if algo_repos:
        lines.extend([
            "",
            "---",
            "",
            "## 🧩 演算法、資料結構與視覺化（Algorithms & Data Structures）",
            "",
            "| 專案 / 儲存庫 | 內容簡介 |",
            "| :--- | :--- |"
        ])
        for r in algo_repos:
            lines.append(f"| [**{r['name']}**]({r['url']}) | {r['desc']} |")

    if project_repos:
        lines.extend([
            "",
            "---",
            "",
            "## 🛠️ 專案導向實戰與動手造輪子（Project-Based Learning & Build Your Own X）",
            "",
            "| 專案 / 儲存庫 | 內容簡介 |",
            "| :--- | :--- |"
        ])
        for r in project_repos:
            lines.append(f"| [**{r['name']}**]({r['url']}) | {r['desc']} |")

    if book_repos:
        lines.extend([
            "",
            "---",
            "",
            "## 📚 計算機科學經典文獻與知識庫（CS Books & References）",
            "",
            "| 資源 / 儲存庫 | 內容簡介 |",
            "| :--- | :--- |"
        ])
        for r in book_repos:
            lines.append(f"| [**{r['name']}**]({r['url']}) | {r['desc']} |")

    lines.extend([
        "",
        "---",
        "",
        "## ⚙️ 知識庫首頁自動同步機制（GitHub Actions Automation）",
        "",
        "本首頁目錄由 **GitHub Actions** 搭配 `generate_readme.py` 定期巡檢並自動同步維護。"
    ])

    lines.append("")
    output_content = "\n".join(lines)

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(output_content)

    os.makedirs("profile", exist_ok=True)
    with open("profile/README.md", "w", encoding="utf-8") as f:
        f.write(output_content)

    print("Generated README.md and profile/README.md for blake-books successfully.")

if __name__ == "__main__":
    main()
