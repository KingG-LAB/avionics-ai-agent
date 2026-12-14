# Avionics AI Agent

**요구사항 기반 항공전자 소프트웨어 설계 및 검증 AI 에이전트**

Requirements-Based Avionics Software Architecture, Model-Based Development and Verification

## 1. 프로젝트 소개 | Project Overview

본 프로젝트는 항공전자 소프트웨어 개발 과정에서 AI Agent를 활용하여 요구사항 분석, 소프트웨어 아키텍처 설계, 모델 기반 코드 생성 및 검증을 수행하는 개발 파이프라인 구축을 목표로 합니다.

AI 생성물의 신뢰성과 재현성을 확보하기 위해 요구사항 추적성, 자동화된 검증, 사람 중심의 검토 절차를 고려합니다.

This project aims to build an AI-assisted development pipeline for avionics software, covering requirements analysis, software architecture design, model-based code generation, and verification.

The project focuses on requirements traceability, automated verification, and human review to ensure the reliability and reproducibility of AI-generated artifacts.

## 2. 프로젝트 목표 | Project Objectives

- 요구사항 기반 소프트웨어 개발 (Requirements-Based Software Development)
- AI 생성물의 근거 및 추적성 확보 (AI Artifact Traceability)
- 모델 기반 개발 (Model-Based Development)
- 소프트웨어 시험 및 검증 자동화 (Automated Software Testing and Verification)
- 사람 중심의 AI 생성물 검토 (Human-in-the-Loop Review)
- 개발 과정의 재현성 확보 (Development Reproducibility)

## 3. 개발 환경 | Development Environment

| Category | Environment |
|---|---|
| Language | Python 3.11.9 |
| IDE | Visual Studio Code |
| Virtual Environment | venv_avionics_ai |
| Version Control | Git, GitHub |
| AI Coding Assistant | OpenAI Codex |
| Documentation | Markdown |
| Operating System | Windows |
| LLM | TBD |

## 4. 진행 상태 | Project Status

**개인 교육 파일럿 · 부분 수행 | Individual educational pilot · partial completion**

### 4.1 파일럿 참여 목적 | Pilot Purpose

교육 참여자의 관점에서 프로젝트를 경험하고, 단계별 활동이 어떻게 연결되는지, 어떤 활동이 학습에 도움이 되는지, 어느 지점에서 추가 안내와 지원이 필요한지 살펴봤습니다.

The pilot explored the project from a learner's perspective to understand how the stages connect, what supports learning, and where additional guidance or support may be needed.

### 4.2 직접 수행 및 AI 지원 범위 | Work Performed and AI Support

**직접 수행 | Performed directly**

정상 입력과 오류가 포함된 입력으로 명세 구조화를 실행하고, 개발용 질의로 검색을 실행했습니다. 검색 결과가 원문 근거를 가리키는 사례를 직접 조회했습니다. 요구사항과 기능의 관계를 논의하고 검증 결과를 표시한 대시보드도 확인했습니다.

The pilot tester ran specification parsing with valid and intentionally invalid inputs, ran retrieval with development queries, and followed a retrieved result back to its source. The tester also discussed how requirements map to functions and reviewed a dashboard showing verification results.

**AI 지원 | AI-assisted work**

AI는 개념 설명과 설계 초안 작성에 쓰였으며, 일부 모델·코드·검증 도구의 작성과 로컬 확인에도 사용됐습니다. 일부 학습 실습에는 가상 자료와 모의 실행 결과를 사용했습니다.

AI helped explain concepts and draft the design. It also assisted with partial models, code, verification tooling, and local checks. Some learning exercises used fictional data and simulated results.

### 4.3 확인 결과와 학습 경험 | Observed Results and Learning

명세 구조화에서 정상 입력과 오류 입력이 서로 다른 판정과 종료 코드로 구분되는 것을 확인했습니다. 검색 결과를 원문과 대조하고 관련 요구사항을 함께 읽으면서, 개별 요구사항이 상위 목적과 설계 판단으로 이어지는 흐름을 살펴봤습니다.

Parsing produced different validation outcomes and exit codes for valid and invalid inputs. Tracing a search result to its source and reading related requirements together helped the tester see how individual requirements inform higher-level objectives and design decisions.

### 4.4 미수행·미검증 범위 | Unperformed and Unverified Work

전체 시스템 통합과 공식 최종 검증은 **미완료**입니다. 후반 단계는 부분 설계, 로컬 검증과 모의 실습 범위에서 확인했으며, 전문 지도와 승인된 환경이 필요한 활동은 미수행으로 남아 있습니다. 확인 결과는 이 개인 파일럿에서 수행한 환경과 사례에 한정됩니다.

Full system integration and formal final verification remain **incomplete**. Later stages were explored through partial design, local checks, and simulated exercises. Activities requiring specialist supervision and an approved environment were left unperformed. The findings apply to the cases and conditions observed in this individual pilot.

### 4.5 자체 교육 품질 평가 | Educational Quality Evaluation

개인 파일럿에서 교육 단계의 연결성, 학습 부담, 자기점검과 지원의 적절성을 살폈습니다. 자체 평가 기준에 따라 직접 수행한 경험과 AI 지원 범위를 구분하고, 관찰에 근거한 개선 의견과 미확인 사항을 기록했습니다.

The pilot examined how the learning stages connect, where learners may face difficulties, and how guidance and self-checks can support them. The evaluation distinguishes the tester's direct experience from AI assistance and records improvement proposals and the limits of the evidence.

[자체 교육 품질 평가 보고서 | Educational Quality Evaluation Report](project_evaluation/05_EVALUATION_REPORT.md)

### 4.6 추가 제출 산출물 범위 | Additional Artifact Scope

추가 제출 대상으로 확인한 소프트웨어는 요구사항 근거 검증 모듈(avagent/evidence.py), 모델 응답 저장·재생 모듈(avagent/gateway.py), 로컬 Ollama 연결 모듈(avagent/local_llm.py)과 패키지 초기화 파일(avagent/__init__.py)입니다. 개발 환경 안내 문서(DEV_SETUP.md)를 함께 포함할 예정입니다.

The additional submission is limited to evidence validation (avagent/evidence.py), model-response recording and replay (avagent/gateway.py), a local Ollama client (avagent/local_llm.py), package initialization (avagent/__init__.py), and the development setup guide (DEV_SETUP.md).

선정한 Python 모듈은 표준 라이브러리만 사용합니다. 로컬 모델을 실제로 호출하려면 별도로 실행 중인 Ollama와 설치된 로컬 모델이 필요합니다. 개별 모듈은 가상 입력과 모의 응답으로 확인했습니다. 이번 제출은 범용 모듈과 교육 평가 자료의 부분 제출이며, 전체 프로젝트 구현·통합 및 공식 최종 검증의 상태는 위 4.4절에 기록했습니다.

The selected Python modules use only the standard library. Live local inference requires a running Ollama service and an installed local model. The modules were checked with synthetic inputs and mocked replies. This submission covers selected modules and educational evaluation artifacts. Section 4.4 describes the scope and status of full project integration and formal verification.

### 4.7 파일럿 수행 경험 | Pilot Experience

**직접 수행 | Performed directly**

정상 입력과 오류가 포함된 입력으로 명세 구조화와 검증을 실행하고 결과를 확인했습니다. 개발용 질의로 문서 검색을 실행한 뒤, 검색 결과에서 원문 근거까지 따라가 내용을 대조했습니다.

I ran specification parsing and validation with valid and invalid inputs. I also ran retrieval on development queries and traced a search result back to its source for comparison.

**AI 지원 | AI assistance**

AI는 개념 이해, 요구사항 간 연결 후보 정리, 설계 초안 및 후반부 일부 확인을 지원했습니다. 직접 실행한 결과와 AI의 제안·확인 내용은 구분해 기록했습니다.

AI supported concept learning, helped identify possible links between requirements, and assisted with design drafts and some later checks. I recorded my own runs separately from AI suggestions and checks.

**학습과 검증 범위 | Learning and verification scope**

검색 결과에서 원문 근거를 찾고, 어떤 요구사항이 설계와 시험에 연결되는지 설명하는 연습을 했습니다. 확인 범위는 직접 실행한 초기 단계와 일부 검토에 한정됩니다. 전체 통합은 미완료이며 공식 최종 검증은 미검증입니다.

I practiced tracing retrieval results to source evidence and explaining how requirements connect to design and testing. My findings cover the early stages I ran and the limited checks I reviewed. Full integration remains incomplete, and formal final verification remains unverified.

[파일럿 수행 보고서 | Pilot Experience Report](docs/REPORT.md) · [산출물 검토 원칙 | Artifact Review Principles](docs/REVIEW_PROCEDURE.md)

## 5. 면책 및 적용 범위 | Disclaimer and Scope

본 프로젝트는 교육 및 학습을 목적으로 진행되며, 실제 항공전자 장비의 운용이나 비행 소프트웨어 인증을 목적으로 하지 않습니다.

This project is intended for educational and learning purposes only. It is not intended for actual avionics operations or flight software certification.
