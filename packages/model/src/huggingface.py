import os
from .compatible import BaseCompatibleProvider
from packages_top.xsschema import EmbedRequest, EmbedResponse
from packages_top.xsfetch import xsfetch

class HuggingFaceProvider(BaseCompatibleProvider):
    def __init__(
        self,
        api_key: str = "",
        base_url: str = "https://router.huggingface.co/v1"
    ):
        # Ưu tiên: tham số truyền vào → biến môi trường → báo lỗi
        resolved_key = api_key or os.getenv("HF_TOKEN", "")
        if not resolved_key:
            raise ValueError(
                "Thiếu HuggingFace API key! "
                "Truyền vào api_key=... hoặc đặt biến môi trường HF_TOKEN trong file .env"
            )
        super().__init__(api_key=resolved_key, base_url=base_url)

    async def embed(self, request: EmbedRequest) -> EmbedResponse:
        # HuggingFace Serverless Inference API cho Embedding
        # HF API Router MỚI NHẤT (cập nhật từ tài liệu HF) giúp bypass lỗi 410
        url = f"https://router.huggingface.co/hf-inference/models/{request.model}/pipeline/feature-extraction"
        headers = {
            "Authorization": f"Bearer {self.api_key}"
        }
        # HF Feature extraction nhận "inputs" thay vì "input"
        payload = {
            "inputs": request.input
        }
        
        # Kết quả trả về của HF thường là 1 danh sách số float trực tiếp: [0.1, 0.2, ...]
        # Hoặc [[0.1, 0.2...]] nếu đưa vào dạng list.
        res = await xsfetch.post(url, headers=headers, json_data=payload)
        
        embedding_vector = []
        if isinstance(res, list):
            if len(res) > 0 and isinstance(res[0], list):
                embedding_vector = res[0]
            else:
                embedding_vector = res
                
        return EmbedResponse(
            embedding=embedding_vector,
            model=request.model,
            usage={}
        )
