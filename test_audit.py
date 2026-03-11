import os
import sys
from dotenv import load_dotenv

# 修正路徑問題：確保能從根目錄正確導入 src 模組
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from src.core.extractor import FileExtractor
from src.core.auditor import ContractAuditor
from src.models.models import AuditResult

# 載入環境變數 (取得 API KEY)
load_dotenv()

def run_cli_audit(file_path: str):
    """
    終端機測試工具：快速執行合約審核並輸出詳細報告
    """
    if not os.path.exists(file_path):
        print(f"❌ 錯誤：找不到檔案 {file_path}")
        return

    print(f"🚀 正在啟動 AI 中立審核引擎...")
    print(f"📄 處理檔案：{file_path}")
    
    try:
        # 1. 初始化提取器與審核器
        extractor = FileExtractor()
        auditor = ContractAuditor()
        
        # 2. 讀取與提取文字
        with open(file_path, "rb") as f:
            content = f.read()
        
        file_ext = file_path.split(".")[-1]
        text = extractor.extract(content, file_ext)
        
        # 3. 執行 AI 審核
        result = auditor.audit(text)
        
        # 4. 輸出正規化報告 (Terminal 格式)
        print("\n" + "="*50)
        print(f"⚖️  合約整體平衡性評估：{result.overall_balance_score}")
        print("="*50)
        
        print(f"\n[📊 正規化基本資訊]")
        print(f" - 合約編號: {result.info.ref_number}")
        print(f" - 簽署日期: {result.info.contract_date}")
        print(f" - 甲方名稱: {result.info.party_a}")
        print(f" - 乙方名稱: {result.info.party_b}")
        print(f" - 產品/數量: {result.info.product_name} ({result.info.quantity_value} {result.info.quantity_unit})")
        print(f" - 交貨條款: {result.info.incoterm}")

        print(f"\n[🔍 關鍵風險偵測]")
        for risk in result.risks:
            print(f" - [{risk.level}] (受影響方：{risk.target_party})")
            print(f"   原因：{risk.reason}")
            if risk.recommendation:
                print(f"   建議：{risk.recommendation}")

        print(f"\n[✅ 條款完整性檢查]")
        for term in result.completeness_check:
            status = "❌ 缺失" if term.is_missing else "⚖️ 顯失公平" if term.is_imbalanced else "✅ 正常"
            print(f" - {term.term_name}: {status}")
            print(f"   分析: {term.comparison_to_standard[:100]}...") # 僅顯示前 100 字

        print(f"\n[📝 執行摘要]")
        print(result.summary)
        print("\n" + "="*50)
        print("✅ 審核完成。")

    except Exception as e:
        print(f"❌ 審核過程中發生錯誤：{str(e)}")

if __name__ == "__main__":
    # 預設測試參考合約
    test_file = "contracts/demo_sample_contract.docx"
    
    # 也可以透過命令列參數傳入：python test_audit.py your_contract.pdf
    if len(sys.argv) > 1:
        test_file = sys.argv[1]
        
    run_cli_audit(test_file)
