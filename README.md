# SmartProcure Legal Auditor - 自動化法律風險評核與數據正規化系統

一個基於生成式 AI 的自動化合約風險評核工具，旨在將複雜的非結構化法律條款轉化為標準化、可量化的企業決策數據。

## 核心價值與痛點解決 (Problem Statement)
在國際貿易與採購流程中，合約審核面臨以下核心挑戰：
*   **人工成本與效率低下**：傳統法務審閱耗時長，難以應對高頻率的交易需求。
*   **風險判定標準不一**：人工審核易受主觀經驗影響，缺乏統一的合規性量化基準。
*   **數據斷層**：合約中的關鍵條款（如付款天數、單價、違約金）儲存於非結構化文本中，無法直接與企業 ERP 或資料庫系統對接，導致數據無法被後續統計分析使用。

本系統透過 AI 技術將合約文本「數據化」，實現單一事實來源 (Single Source of Truth, SSoT) 的數位轉型目標。

## 系統架構 (Solution Architecture)

本系統採用模組化設計，確保高效能的文件解析與精確的風險判定流。

```mermaid
graph TD
    A[原始合約文件 PDF/DOCX] --> B[Microsoft MarkItDown 引擎]
    B --> C[Markdown 結構化文本]
    C --> D[Gemini 3.0 Flash 審核引擎]
    D --> E{Pydantic 數據正規化}
    E --> F[Streamlit 視覺化儀表板]
    E --> G[預留擴展: Google Sheets 自動同步]
    E --> H[預留擴展: SQL 資料庫存儲]
```

### 資料流說明
1.  **擷取層**：利用 Microsoft MarkItDown 引擎，將包含複雜表格的合約文件轉化為 Markdown 格式，最大程度保留法律條款的結構完整性。
2.  **分析層**：調用 Gemini 3.0 Flash 模型，根據預設的國際貿易基準 (如 Incoterms, UCP 600) 執行中立的平衡性審核。
3.  **正規化層**：透過 Pydantic 模型強制執行類型檢查，將文字轉化為 SQL-Ready 的正規化數據（如拆分數值與單位）。
4.  **展示層**：由 Streamlit 驅動的響應式網頁介面，提供直觀的風險等級預警（紅/黃/綠燈）。

## 技術棧 (Tech Stack)
*   **語言**: Python 3.12+
*   **AI 引擎**: Gemini 3.0 Flash (Google GenAI SDK)
*   **文件解析**: Microsoft MarkItDown
*   **資料模型**: Pydantic (Ensuring SSoT)
*   **前端介面**: Streamlit
*   **環境管理**: Python-dotenv

## 快速演示 (Quick Demo)

本專案內建了一個**去標識化**的示範合約，您可以直接執行以下指令，見證 Gemini 3.0 的法律審核實力：

```bash
# 執行 CLI 終端機版審計 (推薦)
python test_audit.py contracts/demo_sample_contract.docx

# 或是啟動 Web 介面並手動上傳 demo 檔案
streamlit run src/ui/app.py
```

您將會看到 AI 如何自動辨識出過長的付款期 (120天)、不公平的違約金 (10%) 以及不穩定的交貨條款 (EXW)。

## 核心功能 (Key Features)
*   **中立平衡性審查**：超越單純的風險找尋，系統會自動判定合約條款偏向買方或賣方，提供客觀的公平性評估。
*   **SSoT 正規化資料模型**：自動提取合約編號、日期、產品類別及精確的商業數值，並進行格式統一化。
*   **多維度風險預警**：針對付款期、違約金、銀行條款及假日條款等關鍵控制點進行深度掃描。
*   **工業級表格解析**：有效解決傳統 OCR 在處理合約價格表時常發生的數據錯位問題。

## 安裝與執行 (Setup & Usage)

### 安全性提示
本專案不包含任何硬編碼的 API 金鑰。所有敏感資訊必須透過 `.env` 檔案管理。

### 步驟
1.  **複製專案**:
    ```bash
    git clone [repository-url]
    cd Contract_RAG
    ```
2.  **安裝依賴**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **配置環境變數**:
    在根目錄建立 `.env` 檔案並加入以下內容：
    ```env
    GOOGLE_API_KEY=your_gemini_api_key_here
    ```
4.  **啟動應用**:
    ```bash
    streamlit run src/ui/app.py
    ```

## 專案結構 (Project Structure)
```text
.
├── src/
│   ├── core/           # 核心邏輯 (擷取與審計引擎)
│   ├── models/         # Pydantic 資料模型定義
│   └── ui/             # Streamlit 介面代碼
├── contracts/          # 合約範本與參考文件
├── test_audit.py       # CLI 快速測試腳本
├── requirements.txt    # 專案依賴清單
└── README.md           # 專案說明文件
```
