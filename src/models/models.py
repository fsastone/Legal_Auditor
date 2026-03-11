from typing import List, Optional, Literal
from pydantic import BaseModel, Field

# 合約基本資訊模型 (SSoT 資料庫設計原則，去標識化)
class ContractInfo(BaseModel):
    id: Optional[str] = Field(None, description="資料庫唯一識別碼")
    ref_number: str = Field(..., description="合約編號")
    contract_date: str = Field(..., description="簽署日期 (YYYY-MM-DD)")
    party_a: str = Field(..., description="甲方名稱 (通常為賣方/買方之一)")
    party_b: str = Field(..., description="乙方名稱 (通常為買方/賣方之一)")
    product_category: str = Field(..., description="產品分類")
    product_name: str = Field(..., description="產品具體名稱")
    quantity_value: float = Field(..., description="數量數值")
    quantity_unit: str = Field(..., description="數量單位")
    price_value: float = Field(..., description="單價數值")
    price_currency: str = Field("USD", description="幣別")
    incoterm: str = Field(..., description="交貨條款 (如：FOB, CFR)")

class TermAnalysis(BaseModel):
    term_name: str = Field(..., description="條款標籤")
    content: str = Field(..., description="合約原文片段")
    is_missing: bool = Field(False)
    is_imbalanced: bool = Field(False, description="是否顯失公平")
    comparison_to_standard: str = Field(..., description="中立的合規性分析與平衡性說明")

class RiskLevel(BaseModel):
    level: Literal["RED", "YELLOW", "GREEN"]
    target_party: str = Field(..., description="此風險主要影響哪一方 (買方/賣方/雙方)")
    reason: str
    recommendation: Optional[str]

class AuditResult(BaseModel):
    info: ContractInfo
    completeness_check: List[TermAnalysis]
    risks: List[RiskLevel]
    overall_balance_score: str = Field(..., description="合約整體平衡性評分 (如：偏向買方/平衡/偏向賣方)")
    summary: str
