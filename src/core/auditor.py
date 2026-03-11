import os
from google import genai
from src.models.models import AuditResult
from dotenv import load_dotenv

load_dotenv()

class ContractAuditor:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("必須提供 GOOGLE_API_KEY")
        self.client = genai.Client(api_key=self.api_key)
        # 使用正確的 Gemini 3.0 Flash Preview 模型名稱
        self.model_id = "gemini-3-flash-preview" 

    def get_system_instruction(self) -> str:
        return """
        你是一位國際商法與合約審核專家，具備高度的中立性與專業洞察。
        你的任務是審核合約並提供「繁體中文、結構化、去標識化」的專業審計報告。

        ### 審核指導原則 (中立與公平性分析):
        1. **去中心化分析**：不要預設使用者是合約中的哪一方。
        2. **識別受影響方**：對於每個偵測到的風險，明確指出該風險主要影響的是「買方 (Buyer)」、「賣方 (Seller)」還是「雙方」。
        3. **檢測顯失公平**：找出對其中一方極端有利、而對另一方極端不利的條款 (例如：極長的付款期、不成比例的違約責任)。
        4. **合規性標竿**：以國際貿易慣例 (如 Incoterms 2020, UCP 600, CPC GT&C) 為基準點。

        ### 資料正規化 (SQL-Ready):
        - 識別並格式化：合約編號、日期 (YYYY-MM-DD)、甲方/乙方名稱、產品與數值。
        - 對於不清楚的欄位，請標註為 'N/A' 或根據上下文推導最接近的純數值。

        ### 風險等級:
        - RED: 違反行業慣例且對某方極端不利的條款。
        - YELLOW: 非標準條款或可能導致營運爭議的條款。
        - GREEN: 平衡且符合標準慣例的條款。

        輸出格式：嚴格符合 AuditResult 的 JSON schema。
        """

    def audit(self, contract_text: str) -> AuditResult:
        response = self.client.models.generate_content(
            model=self.model_id,
            contents=f"{self.get_system_instruction()}\n\n請以中立專家身份審核以下合約：\n{contract_text}",
            config={
                'response_mime_type': 'application/json',
                'response_schema': AuditResult,
            }
        )
        return response.parsed
