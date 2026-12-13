"""Validate that generated elements cite evidence retrieved for their own call."""

from collections.abc import Collection, Mapping


def read_nonempty_id_list(element: dict, field: str, issues: list[str]) -> list[str]:
    value = element.get(field)
    if not isinstance(value, list) or not value or any(
        not isinstance(identifier, str) or not identifier.strip()
        for identifier in value
    ):
        issues.append(f"{field}에 비어 있지 않은 ID 목록이 필요합니다.")
        return []
    return value


def check_evidence(
    element: dict,
    requirement_ids: Collection[str],
    chunk_ref_ids: Mapping[str, str],
    retrieved_by_call: Mapping[str, Collection[str]],
) -> list[str]:
    """Return citation errors for a single generated element."""
    if not isinstance(element, dict):
        return ["생성 요소는 JSON 객체여야 합니다."]

    issues = []
    element_id = element.get("id")
    if not isinstance(element_id, str) or not element_id.strip():
        issues.append("생성 요소의 id가 필요합니다.")

    call_id = element.get("call_id")
    retrieved = retrieved_by_call.get(call_id) if isinstance(call_id, str) else None
    if retrieved is None:
        issues.append(f"검색 기록이 없는 call_id: {call_id!r}")

    req_ids = read_nonempty_id_list(element, "req_ids", issues)
    evidence_ids = read_nonempty_id_list(element, "evidence_chunks", issues)

    covered_requirements = set()
    for chunk_id in dict.fromkeys(evidence_ids):
        if chunk_id not in chunk_ref_ids:
            issues.append(f"존재하지 않는 청크: {chunk_id}")
            continue
        if retrieved is not None and chunk_id not in retrieved:
            issues.append(f"해당 호출에서 검색되지 않은 청크: {chunk_id}")
            continue
        covered_requirements.add(chunk_ref_ids[chunk_id])

    for req_id in dict.fromkeys(req_ids):
        if req_id not in requirement_ids:
            issues.append(f"존재하지 않는 요구사항 ID: {req_id}")
        elif req_id not in covered_requirements:
            issues.append(f"인용 청크가 뒷받침하지 않는 요구사항 ID: {req_id}")

    return issues


def partition_elements(
    elements: list[dict],
    requirement_ids: Collection[str],
    chunk_ref_ids: Mapping[str, str],
    retrieved_by_call: Mapping[str, Collection[str]],
) -> tuple[list[dict], list[dict]]:
    """Keep valid elements and return separate records for rejected evidence."""
    accepted = []
    rejected = []

    for element in elements:
        issues = check_evidence(element, requirement_ids, chunk_ref_ids, retrieved_by_call)
        if issues:
            rejected.append({
                "artifact_id": element.get("id") if isinstance(element, dict) else None,
                "call_id": element.get("call_id") if isinstance(element, dict) else None,
                "errors": issues,
            })
        else:
            accepted.append(element)

    return accepted, rejected
