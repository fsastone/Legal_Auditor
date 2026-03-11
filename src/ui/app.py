import streamlit as st
import os
import sys
import pandas as pd
from dotenv import load_dotenv

# 路徑修復
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.abspath(os.path.join(current_dir, "../../"))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

from src.core.extractor import FileExtractor
from src.core.auditor import ContractAuditor
from src.models.models import AuditResult

load_dotenv()

st.set_page_config(page_title="SmartProcure 合約審核系統", layout="wide")

def main():
    st.title("🛡️ SmartProcure 法律風險與平衡性審核 (PoC)")
    st.markdown("基於 **Microsoft MarkItDown** 與 **Gemini 3.0 Flash** 的中立合約分析引擎。")
    
    api_key = os.getenv("GOOGLE_API_KEY")

    with st.sidebar:
        st.header("📋 控制台")
        st.subheader("歷史審核紀錄")
        st.info("💡 雲端同步預留 (Phase 3: Google Sheets)")
        if st.button("查看近期歷史記錄 (Demo)", use_container_width=True):
            st.toast("正在連接資料庫...")
            st.dataframe(pd.DataFrame({
                "日期": ["2026-03-10", "2026-03-11"],
                "合約編號": ["SPS33832", "SPP29057"],
                "平衡性": ["平衡", "偏向賣方"]
            }))

        st.divider()
        st.markdown("### 風險判定指標")
        st.error("🔴 極端付款期 / 不對等罰則")
        st.warning("🟡 非標準交貨條款 / 缺失保障條款")

    if not api_key:
        st.error("❌ 找不到 GOOGLE_API_KEY！請確保根目錄已建立 .env 檔案。")
        return

    uploaded_file = st.file_uploader("請上傳合約檔案 (PDF/DOCX)", type=["pdf", "docx"])

    if uploaded_file:
        if st.button("執行中立法律審核"):
            with st.spinner("AI 正在執行多維度平衡性審查..."):
                try:
                    extractor = FileExtractor()
                    file_content = uploaded_file.read()
                    file_ext = uploaded_file.name.split(".")[-1]
                    text = extractor.extract(file_content, file_ext)

                    auditor = ContractAuditor(api_key=api_key)
                    result = auditor.audit(text)

                    display_results(result)
                except Exception as e:
                    st.error(f"分析失敗：{str(e)}")

def display_results(result: AuditResult):
    # 顯示整體平衡性評分
    score = result.overall_balance_score
    st.info(f"### ⚖️ 合約整體平衡性評估：{score}")
    
    st.divider()

    c1, c2 = st.columns([1, 1.5])

    with c1:
        st.subheader("📊 正規化基本資訊")
        info = result.info
        data_rows = [
            ["合約編號", info.ref_number],
            ["日期", info.contract_date],
            ["甲方名稱", info.party_a],
            ["乙方名稱", info.party_b],
            ["產品類別", info.product_category],
            ["具體產品", info.product_name],
            ["數量", f"{info.quantity_value} {info.quantity_unit}"],
            ["價格", f"{info.price_value} {info.price_currency}"],
            ["交貨條款", info.incoterm]
        ]
        st.table(pd.DataFrame(data_rows, columns=["欄位", "數值"]))

    with c2:
        st.subheader("🔍 合約條款平衡性分析")
        
        st.write("**關鍵風險與受影響方：**")
        for risk in result.risks:
            color = "red" if risk.level == "RED" else "orange" if risk.level == "YELLOW" else "green"
            st.markdown(f"- :{color}[{risk.level}] (受影響方：**{risk.target_party}**) - {risk.reason}")
            if risk.recommendation:
                st.caption(f"💡 建議方案：{risk.recommendation}")

        st.divider()
        st.write("**條款合規與公平性對比：**")
        comp_df = pd.DataFrame([
            {
                "條款": t.term_name, 
                "狀態": "缺失" if t.is_missing else "✅ 正常" if not t.is_imbalanced else "⚖️ 顯失公平", 
                "分析說明": t.comparison_to_standard
            } for t in result.completeness_check
        ])
        st.dataframe(comp_df, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("📝 執行摘要")
    st.write(result.summary)

if __name__ == "__main__":
    main()
