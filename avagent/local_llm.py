"""Request JSON responses from a local Ollama model."""

import http.client
import json


class OllamaClient:
    def __init__(self, model: str, port: int = 11434):
        self.model = model.strip()
        self.port = port
        if not self.model:
            raise ValueError("설치된 로컬 모델 이름을 입력해야 합니다.")
        if not 1 <= port <= 65535:
            raise ValueError("로컬 모델 포트는 1~65535 범위여야 합니다.")

    def _request(self, path: str, payload: dict, timeout: int) -> dict:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=timeout)
        try:
            connection.request("POST", path, body=body, headers={"Content-Type": "application/json"})
            with connection.getresponse() as response:
                if response.status == 404 and path == "/api/show":
                    raise ValueError("Ollama에서 지정한 로컬 모델을 찾지 못했습니다.")
                if response.status != 200:
                    raise ValueError(f"로컬 Ollama 요청 실패 (HTTP {response.status}, {path}).")
                result = json.loads(response.read())
        except (OSError, http.client.HTTPException) as error:
            raise ValueError(
                f"127.0.0.1:{self.port}의 Ollama 요청에 실패했습니다 ({type(error).__name__})."
            ) from error
        finally:
            connection.close()
        if not isinstance(result, dict):
            raise ValueError(f"로컬 Ollama 응답은 JSON 객체여야 합니다 ({path}).")
        return result

    def check_model(self) -> None:
        """Verify model availability before sending a project prompt."""
        result = self._request("/api/show", {"model": self.model}, timeout=5)
        if result.get("remote_model") or result.get("remote_host"):
            raise ValueError("Ollama에서 원격 모델로 표시된 모델은 사용할 수 없습니다.")

    def generate(self, prompt: str) -> bytes:
        """Return the model's JSON text as UTF-8 bytes."""
        result = self._request("/api/chat", {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
            "format": "json",
        }, timeout=180)
        message = result.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if result.get("done") is not True or not isinstance(content, str) or not content.strip():
            raise ValueError("로컬 Ollama에서 완료된 응답 본문을 받지 못했습니다.")
        if result.get("done_reason") == "length":
            raise ValueError("로컬 Ollama가 길이 제한으로 응답 생성을 중단했습니다.")
        return content.encode("utf-8")
