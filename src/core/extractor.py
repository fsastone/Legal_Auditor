import io
import os
import tempfile
from markitdown import MarkItDown
from typing import Union

class FileExtractor:
    """
    文件提取類別：使用 Microsoft MarkItDown 引擎將各種檔案轉換為 Markdown 格式
    """
    def __init__(self):
        # 初始化 MarkItDown 轉換引擎
        self.md = MarkItDown()

    def extract(self, file_content: bytes, file_extension: str) -> str:
        """
        將二進位檔案內容存入臨時檔案，並轉換為 Markdown 文字
        """
        # 1. 建立具有正確副檔名的臨時檔案
        suffix = f".{file_extension.lower()}"
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
            temp_file.write(file_content)
            temp_path = temp_file.name

        try:
            # 2. 執行轉換 (MarkItDown 會根據副檔名選擇轉換器)
            result = self.md.convert(temp_path)
            
            # 3. 檢查轉換結果是否有效
            if not result or not result.text_content:
                raise ValueError("無法從該檔案中提取任何文字。請檢查檔案是否加密或損毀。")
            
            return result.text_content
            
        except Exception as e:
            # 提供更直觀的錯誤訊息 (針對 PDF 依賴等常見問題)
            error_msg = str(e)
            if "MissingDependencyException" in error_msg:
                raise ValueError("系統缺少 PDF 解析組件。請執行 'pip install markitdown[all]' 並重新啟動。")
            else:
                raise ValueError(f"檔案解析失敗: {error_msg}")
        finally:
            # 4. 確保臨時檔案被安全刪除，避免占用硬碟空間
            if os.path.exists(temp_path):
                os.remove(temp_path)
