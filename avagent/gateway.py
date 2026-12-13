"""Record model responses and replay them from the local prompt-hash cache."""

import hashlib
import json
from collections.abc import Callable
from pathlib import Path
from tempfile import TemporaryDirectory


DEFAULT_CACHE_DIR = Path("llm_cache")


class CacheMissError(FileNotFoundError):
    """The replay cache does not contain this prompt hash."""


def cache_path_for_prompt(prompt: str, cache_dir: Path) -> Path:
    """Return the cache path shared by response recording and replay."""
    prompt_sha256 = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
    return cache_dir / f"{prompt_sha256}.json"


def _validate_call(prompt: str, call_id: str, operator: str, retrieved_ids: list[str]) -> None:
    for name, value in (("prompt", prompt), ("call_id", call_id), ("operator", operator)):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{name}에 비어 있지 않은 문자열이 필요합니다.")
    if not isinstance(retrieved_ids, list) or any(
        not isinstance(chunk_id, str) or not chunk_id.strip()
        for chunk_id in retrieved_ids
    ):
        raise ValueError("retrieved_ids는 청크 ID 목록이어야 합니다.")


def _response_and_log(
    response_bytes: bytes, cached_path: Path, call_id: str, operator: str,
    retrieved_ids: list[str], mode: str,
) -> tuple[dict, dict]:
    response = json.loads(response_bytes.decode("utf-8-sig"))
    if not isinstance(response, dict):
        raise ValueError(f"모델 응답은 JSON 객체여야 합니다: {cached_path.stem}")

    log_row = {
        "call_id": call_id,
        "prompt_sha256": cached_path.stem,
        "retrieved_ids": list(retrieved_ids),
        "response_sha256": hashlib.sha256(response_bytes).hexdigest(),
        "mode": mode,
        "operator": operator,
    }
    return response, log_row


def replay_call(
    prompt: str,
    *,
    call_id: str,
    operator: str,
    retrieved_ids: list[str],
    cache_dir: Path = DEFAULT_CACHE_DIR,
) -> tuple[dict, dict]:
    """Return the cached response and a generation-log row for this call."""
    _validate_call(prompt, call_id, operator, retrieved_ids)
    cached_path = cache_path_for_prompt(prompt, cache_dir)
    try:
        response_bytes = cached_path.read_bytes()
    except FileNotFoundError as error:
        raise CacheMissError(f"재생 캐시에 없는 prompt_sha256: {cached_path.stem}") from error
    return _response_and_log(response_bytes, cached_path, call_id, operator, retrieved_ids, "replay")


def live_call(
    prompt: str,
    *,
    call_id: str,
    operator: str,
    retrieved_ids: list[str],
    generate: Callable[[str], bytes],
    cache_dir: Path = DEFAULT_CACHE_DIR,
) -> tuple[dict, dict]:
    """Generate a response and save the exact bytes accepted by replay."""
    _validate_call(prompt, call_id, operator, retrieved_ids)
    cached_path = cache_path_for_prompt(prompt, cache_dir)
    response_bytes = generate(prompt)
    result = _response_and_log(response_bytes, cached_path, call_id, operator, retrieved_ids, "live")

    cache_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".response-", dir=cache_dir) as staging_dir:
        staged_path = Path(staging_dir) / cached_path.name
        staged_path.write_bytes(response_bytes)
        staged_path.replace(cached_path)
    return result
