# 개발 환경 시작 가이드

VS Code를 다시 열거나 새 PowerShell 터미널을 열었을 때 프로젝트 루트로 이동하고, 기존 가상환경을 활성화한 뒤 Python과 Git 상태를 확인합니다. 가상환경이 이미 준비되어 있다면 [Quick Start](#7-quick-start)부터 진행하세요.

## 상황별 시작점

지금 상황에 해당하는 행에서 첫 명령과 다음 확인 항목을 찾으세요.

| 지금 상황 | 먼저 할 일 | 다음 단계 |
| --- | --- | --- |
| VS Code나 PowerShell을 다시 열었고 기존 가상환경이 있음 | `Get-Location`으로 프로젝트 위치를 확인합니다. | [Quick Start](#7-quick-start)로 활성화와 기본 점검을 진행합니다. |
| 새 컴퓨터이고 가상환경 폴더가 없음 | `py -3.11 --version`으로 `Python 3.11.9`인지 확인합니다. | [최초 환경 구축](#최초-환경-구축)에서 가상환경을 만듭니다. |
| 폴더 이동이 실패했거나 현재 위치가 헷갈림 | `Get-Location`으로 현재 폴더를 확인합니다. | [프로젝트 폴더 이동](#2-프로젝트-폴더-이동)에서 현재 위치에 맞는 `Set-Location` 명령을 고릅니다. |
| 프로젝트 루트에 있고 가상환경 활성화만 필요함 | `.\venv_avionics_ai\Scripts\Activate.ps1`을 실행합니다. | [활성화 확인](#활성화-명령과-확인-방법)에서 실제 Python 경로를 봅니다. |
| 환경 이름은 보이는데 다른 Python이 실행됨 | `python -c "import sys; print(sys.executable)"`으로 실제 실행 파일을 봅니다. | [Python 경로 진단](#python-실행-경로가-다름)에서 PowerShell이 선택한 명령을 확인합니다. |
| 터미널에서는 되는데 VS Code 편집기에서만 import 오류가 남 | VS Code 명령 팔레트에서 `Python: Select Interpreter`를 실행합니다. | [편집기 인터프리터 확인](#vs-code-편집기에서만-모듈을-찾지-못함)에서 터미널과 같은 Python을 선택합니다. |
| 설치 버전이나 의존성 충돌을 확인하고 싶음 | 설치 목록은 `python -m pip list`, 의존성 충돌은 `python -m pip check`로 확인합니다. | [Python·pip 점검](#4-개발-환경-정상-상태-확인)에서 결과를 해석합니다. |
| `Activate.ps1`이 정책 오류로 차단됨 | `Get-ExecutionPolicy -List`로 정책 적용 범위를 확인합니다. | [실행 정책 오류](#powershell-실행-정책으로-활성화가-차단됨)에서 가상환경 Python을 직접 호출합니다. |
| 브랜치나 변경 파일을 확인하고 싶음 | 상세 상태는 `git status`, 파일 목록은 `git status --short`를 사용합니다. | [Git 상태 확인](#5-git-상태-확인)에서 스테이징 여부와 이력을 확인합니다. |
| GitHub 비공개 저장소에 실제로 접속되는지 확인하고 싶음 | `git remote -v`로 이름을 확인한 뒤 `git ls-remote --exit-code origin HEAD`를 실행합니다. | [원격 저장소 접근 확인](#원격-저장소-접근-확인)에서 종료 코드를 해석합니다. |

## 1. 개발 환경 개요

| 항목 | 프로젝트 기준 |
| --- | --- |
| 운영체제 | Windows |
| 편집기 | Visual Studio Code |
| 터미널 | PowerShell |
| Python | 3.11.9 |
| 가상환경 | `venv_avionics_ai` |
| 가상환경 인터프리터 | 프로젝트 루트 기준 `.\venv_avionics_ai\Scripts\python.exe` |
| 버전 관리 | Git, GitHub 비공개 저장소(Private Repository) |
| 기본 브랜치 | `main` |

### 최초 환경 구축

새 컴퓨터처럼 기존 가상환경이 없는 경우에만 이 절차를 사용합니다. VS Code에서 프로젝트 폴더를 열고, 프로젝트 루트에서 실행하세요. Windows Python Launcher의 `py -3.11`은 3.11 계열을 선택하므로, 아래에서 패치 버전까지 확인합니다.

```powershell
if (-not (Test-Path -LiteralPath '.\AGENTS.md' -PathType Leaf)) {
    throw '먼저 avionics-ai-agent 프로젝트 루트로 이동하세요.'
}
if (Test-Path -LiteralPath '.\venv_avionics_ai') {
    throw '기존 가상환경이 있습니다. 일상적인 시작 절차를 사용하세요.'
}

$basePythonVersion = py -3.11 --version
if ($LASTEXITCODE -ne 0 -or $basePythonVersion -ne 'Python 3.11.9') {
    throw 'Python Launcher에서 Python 3.11.9를 선택할 수 있는지 확인하세요.'
}

py -3.11 -m venv .\venv_avionics_ai
```

정상적으로 생성되면 `venv_avionics_ai\Scripts`에 `Activate.ps1`과 `python.exe`가 생깁니다. `py`를 찾을 수 없거나 버전이 다르면 먼저 프로젝트 기준에 맞는 Python 설치를 확인하세요. 새 가상환경의 프로젝트 의존성은 승인된 초기 구축 절차에 따라 준비합니다. [Python 3.11 가상환경 문서](https://docs.python.org/3.11/library/venv.html) · [Windows용 Python 문서](https://docs.python.org/3.11/using/windows.html)

### 일상적인 시작

VS Code에서 **파일 → 폴더 열기**로 `avionics-ai-agent`를 열고, **터미널 → 새 터미널**에서 PowerShell을 선택합니다. 현재 위치를 확인한 뒤 기존 가상환경을 활성화하고 점검합니다. VS Code의 실행·디버깅에 같은 환경을 사용하려면 명령 팔레트(`Ctrl+Shift+P`)에서 `Python: Select Interpreter`를 실행해 `venv_avionics_ai\Scripts\python.exe`를 선택합니다. [VS Code Python 환경 문서](https://code.visualstudio.com/docs/python/environments)

## 2. 프로젝트 폴더 이동

### 현재 위치 확인과 절대경로 이동

`Get-Location`은 현재 PowerShell 작업 경로를 표시합니다. 프로젝트 폴더를 어디에 두었는지 알고 있다면 아래 명령으로 현재 위치와 관계없이 이동할 수 있습니다. 입력창에는 `avionics-ai-agent` 폴더의 전체 경로를 따옴표 없이 붙여 넣으세요.

```powershell
Get-Location
$projectRoot = Read-Host 'avionics-ai-agent 폴더의 절대경로'
Set-Location -LiteralPath $projectRoot -ErrorAction Stop
Get-Location
Test-Path -LiteralPath '.\AGENTS.md' -PathType Leaf
```

이동 후 경로의 마지막 폴더가 `avionics-ai-agent`이고, `Test-Path`가 `True`이면 프로젝트 지침 파일을 기준으로 루트 위치를 확인한 것입니다.

### 현재 위치에 따른 상대경로 이동

상대경로는 현재 폴더를 기준으로 해석됩니다. `.\`는 현재 폴더, `..\`는 한 단계 위 폴더입니다.

| 현재 위치 | 실행할 명령 |
| --- | --- |
| 이미 `avionics-ai-agent` 안 | `Get-Location`으로 위치 확인 |
| `avionics-ai-agent`의 바로 위 폴더 | `Set-Location -LiteralPath '.\avionics-ai-agent'` |
| 프로젝트와 같은 상위 폴더의 `learning_lab` 안 | `Set-Location -LiteralPath '..\avionics-ai-agent'` |
| `learning_lab\document_retrieval` 안 | `Set-Location -LiteralPath '..\..\avionics-ai-agent'` |

예를 들어 현재 위치가 프로젝트의 바로 위 폴더라면 다음을 실행합니다.

```powershell
Set-Location -LiteralPath '.\avionics-ai-agent' -ErrorAction Stop
Get-Location
```

## 3. Python 가상환경 활성화

### 활성화 명령과 확인 방법

프로젝트 루트의 PowerShell에서 실행합니다.

```powershell
.\venv_avionics_ai\Scripts\Activate.ps1
$env:VIRTUAL_ENV
python -c "import sys; print(sys.executable)"
python -c "import sys; print(sys.prefix != sys.base_prefix)"
```

| 확인 항목 | 정상적인 기대 결과 |
| --- | --- |
| 터미널 프롬프트 | 기본 설정에서는 앞에 `(venv_avionics_ai)`가 표시됩니다. |
| `$env:VIRTUAL_ENV` | 활성화한 `venv_avionics_ai` 폴더의 전체 경로가 표시됩니다. |
| `sys.executable` | 현재 `avionics-ai-agent\venv_avionics_ai\Scripts\python.exe`의 전체 경로가 표시됩니다. |
| `sys.prefix != sys.base_prefix` | `True`이면 현재 Python 프로세스가 가상환경에서 실행 중입니다. |

활성화는 현재 PowerShell 세션의 `PATH`를 조정합니다. 프롬프트 모양은 설정에 따라 달라질 수 있으므로, 실제 사용 중인 Python은 `sys.executable`을 기준으로 확인하세요. 가상환경의 실행 파일을 직접 호출하는 경우에는 `VIRTUAL_ENV`가 비어 있어도 해당 Python을 사용할 수 있습니다. [Python 3.11 가상환경 문서](https://docs.python.org/3.11/library/venv.html#how-venvs-work)

### 비활성화

```powershell
deactivate
$env:VIRTUAL_ENV
```

활성화되어 있던 환경의 프롬프트 표시가 사라지고 `VIRTUAL_ENV`가 비어 있는 상태로 돌아가는 것이 일반적입니다. [Python 3.11 가상환경 문서](https://docs.python.org/3.11/library/venv.html#how-venvs-work)

## 4. 개발 환경 정상 상태 확인

### Python과 pip 버전 확인

가상환경을 활성화한 직후나 예상과 다른 Python이 실행될 때 확인합니다.

```powershell
python --version
python -m pip --version
```

### 설치 목록과 의존성 확인

설치된 패키지와 버전을 볼 때는 `pip list`를, 설치된 패키지 사이의 의존성 충돌이나 누락을 점검할 때는 `pip check`를 사용합니다.

```powershell
python -m pip list
python -m pip check
$LASTEXITCODE
```

| 명령 | 목적과 결과 해석 |
| --- | --- |
| `python --version` | 프로젝트 기준인 `Python 3.11.9`인지 확인합니다. |
| `python -m pip --version` | pip 버전과 위치를 표시합니다. 위치가 프로젝트 가상환경의 `Lib\site-packages` 아래인지 확인합니다. |
| `python -m pip list` | 현재 환경에 설치된 패키지와 버전을 나열합니다. 필요한 패키지가 있는지 확인합니다. |
| `python -m pip check` | 설치된 패키지 사이의 누락된 의존성이나 버전 충돌을 검사합니다. 정상 출력은 `No broken requirements found.`이며 종료 코드는 `0`입니다. |
| `$LASTEXITCODE` | 직전에 실행한 외부 명령의 종료 코드를 표시합니다. `pip check` 직후에 확인합니다. |

`python -m pip`는 방금 확인한 Python으로 pip를 호출합니다. `pip check`는 설치된 패키지의 의존성 점검이며 프로젝트 실행이나 테스트 결과는 별도로 확인합니다. [pip list 문서](https://pip.pypa.io/en/stable/cli/pip_list/) · [pip check 문서](https://pip.pypa.io/en/stable/cli/pip_check/)

## 5. Git 상태 확인

### 현재 브랜치와 변경 파일 확인

작업을 시작할 때는 `git status`로 브랜치와 변경 상태를 함께 확인합니다. 파일 목록을 빠르게 볼 때는 `git status --short`, 브랜치 이름만 필요할 때는 `git branch --show-current`를 사용합니다.

```powershell
git branch --show-current
git status
git status --short
```

| 명령 | 목적과 결과 해석 |
| --- | --- |
| `git branch --show-current` | 현재 브랜치 이름을 표시합니다. 기본 브랜치에서 작업하는 경우 `main`이 나타납니다. 출력이 비어 있으면 `git status`에서 detached HEAD 상태인지 확인합니다. |
| `git status` | 현재 브랜치, 스테이징 여부, 새 파일 등을 확인합니다. 변경 사항이 없으면 보통 `nothing to commit, working tree clean`이 표시됩니다. 추적 브랜치 대비 앞섬·뒤처짐은 로컬에 저장된 추적 정보 기준입니다. |
| `git status --short` | 파일 상태를 짧게 표시합니다. `??`는 미추적 파일입니다. 추적 파일의 두 상태 칸에서 첫째는 스테이징 영역, 둘째는 작업 폴더 상태입니다. 예를 들어 둘째 칸의 `M`은 아직 스테이징하지 않은 수정을 뜻합니다. |

현재 브랜치와 변경 파일이 작업 목적에 맞는지 확인하세요. `commit`, `push`, `pull`, `merge`는 `AGENTS.md`의 승인 규칙을 따릅니다. [Git status 문서](https://git-scm.com/docs/git-status) · [Git branch 문서](https://git-scm.com/docs/git-branch)

### 최근 커밋 확인

마지막 작업 내용을 파악할 때 실행합니다. 현재 커밋부터 최대 5개가 짧은 커밋 ID와 제목으로 표시됩니다. [Git log 문서](https://git-scm.com/docs/git-log)

```powershell
git --no-pager log -5 --oneline
```

### 원격 이름과 주소 확인

어떤 원격이 등록되어 있는지 볼 때 실행합니다. 보통 `origin`과 fetch·push 주소가 표시됩니다. 이 단계에서 확인하는 범위는 로컬 원격 설정입니다. [Git remote 문서](https://git-scm.com/docs/git-remote)

```powershell
git remote -v
```

### 원격 저장소 접근 확인

GitHub 비공개 저장소에 실제로 접근할 수 있는지 점검해야 할 때, `git remote -v`에서 원격 이름이 `origin`인지 확인한 뒤 실행합니다. 이름이 다른 경우 등록된 원격 이름을 사용하세요.

```powershell
git ls-remote --exit-code origin HEAD
$LASTEXITCODE
```

접근과 참조 조회에 성공하면 커밋 ID와 `HEAD`가 표시되고 종료 코드는 `0`입니다. `2`는 일치하는 참조가 없다는 뜻입니다. 인증 또는 네트워크 오류가 나면 오류 문구를 확인하고, 비공개 저장소 접근 권한이나 네트워크 상태를 점검하세요. 이 명령은 원격 참조 조회만 수행합니다. [Git ls-remote 문서](https://git-scm.com/docs/git-ls-remote)

## 6. 자주 발생하는 오류 및 해결 방법

### 잘못된 상대경로로 폴더 이동이 실패함

`Cannot find path`가 표시되면 먼저 현재 위치를 확인합니다. 프로젝트의 부모 폴더일 때만 `.\avionics-ai-agent`가 올바른 상대경로입니다. 위치를 확신하기 어렵다면 [절대경로 이동 절차](#현재-위치-확인과-절대경로-이동)를 사용합니다.

```powershell
Get-Location
Test-Path -LiteralPath '.\avionics-ai-agent' -PathType Container
```

### 새 터미널에서 가상환경 표시가 없음

새 터미널은 별도 PowerShell 세션입니다. `VIRTUAL_ENV`가 비어 있고 `sys.executable`이 가상환경 밖을 가리키면 프로젝트 루트에서 아래 명령을 실행해 활성화합니다.

```powershell
.\venv_avionics_ai\Scripts\Activate.ps1
$env:VIRTUAL_ENV
python -c "import sys; print(sys.executable)"
```

### Python 실행 경로가 다름

환경 이름이 표시되어도 실제 실행 경로를 확인해야 할 때는 아래 두 명령을 사용합니다. `Get-Command`는 PowerShell이 선택한 명령을, `sys.executable`은 실제로 실행된 Python 파일을 표시합니다.

```powershell
Get-Command python | Select-Object Name, CommandType, Source
python -c "import sys; print(sys.executable)"
```

예상 경로와 다르면 새 PowerShell 터미널에서 프로젝트 루트로 이동한 뒤 다시 활성화하세요.

### VS Code 편집기에서만 모듈을 찾지 못함

터미널 경로가 올바른데 편집기에서 모듈을 찾지 못하면 `Python: Select Interpreter`에서 동일한 실행 파일을 선택하세요. [VS Code Python 환경 문서](https://code.visualstudio.com/docs/python/environments)

### 라이브러리 의존성 오류

`pip check`가 의존성 누락이나 버전 충돌을 표시하면 먼저 Python 실행 경로를 확인합니다. 오류에 표시된 패키지명과 요구 버전을 `pip list`의 설치 버전 및 프로젝트의 의존성 기준과 비교하세요. 필요한 변경은 프로젝트의 승인 절차에 따릅니다. [pip check 문서](https://pip.pypa.io/en/stable/cli/pip_check/)

### PowerShell 실행 정책으로 활성화가 차단됨

`running scripts is disabled on this system` 또는 `PSSecurityException`이 보이면 현재 세션에 적용된 정책과 범위를 확인합니다.

```powershell
Get-ExecutionPolicy
Get-ExecutionPolicy -List
```

정책을 유지하면서도 가상환경의 Python 실행 파일을 직접 호출해 점검할 수 있습니다. 아래 명령은 프로젝트 루트에서 실행합니다.

```powershell
& '.\venv_avionics_ai\Scripts\python.exe' --version
& '.\venv_avionics_ai\Scripts\python.exe' -m pip check
```

활성화 자체가 필요하고 `MachinePolicy` 또는 `UserPolicy`가 설정되어 있다면 조직에서 허용한 절차를 확인하세요. [PowerShell 실행 정책 문서](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_execution_policies) · [Python 3.11 가상환경 문서](https://docs.python.org/3.11/library/venv.html#how-venvs-work)

## 7. Quick Start

기존 가상환경이 있는 상태에서 VS Code를 다시 열거나 새 터미널을 열었다면 아래 블록을 실행하세요. 프로젝트 루트 밖에서는 전체 경로를 입력합니다. 정상적으로 진행되면 가상환경 Python 경로, `Python 3.11.9`, `pip check` 결과와 현재 Git 상태가 순서대로 표시됩니다. 설치 목록, 최근 커밋, 원격 연결은 [상황별 시작점](#상황별-시작점)에서 필요한 명령을 골라 확인합니다.

```powershell
# 1. 프로젝트 위치 확인
Get-Location

if ((Split-Path -Path (Get-Location).Path -Leaf) -ne 'avionics-ai-agent') {
    $projectRoot = Read-Host 'avionics-ai-agent 폴더의 절대경로'
    Set-Location -LiteralPath $projectRoot -ErrorAction Stop
}

if ((Split-Path -Path (Get-Location).Path -Leaf) -ne 'avionics-ai-agent' -or
    -not (Test-Path -LiteralPath '.\AGENTS.md' -PathType Leaf)) {
    throw 'avionics-ai-agent 프로젝트 루트인지 확인하세요.'
}
Get-Location

# 2. 기존 가상환경 활성화
$activationScript = '.\venv_avionics_ai\Scripts\Activate.ps1'
if (-not (Test-Path -LiteralPath $activationScript -PathType Leaf)) {
    throw '기존 가상환경의 Activate.ps1을 찾을 수 없습니다.'
}
& $activationScript
$env:VIRTUAL_ENV

# 3. Python 경로, 버전, 의존성 확인
$expectedPython = (Resolve-Path -LiteralPath '.\venv_avionics_ai\Scripts\python.exe' -ErrorAction Stop).Path
$actualPython = python -c "import sys; print(sys.executable)"
if ($LASTEXITCODE -ne 0 -or $actualPython -ne $expectedPython) {
    throw "Python 실행 경로를 확인하세요. 기대 경로 = $expectedPython, 실제 경로 = $actualPython"
}
$actualPython

$pythonVersion = python --version
if ($LASTEXITCODE -ne 0 -or $pythonVersion -ne 'Python 3.11.9') {
    throw "Python 3.11.9가 필요합니다. 확인한 결과 = $pythonVersion"
}
$pythonVersion

python -m pip --version
python -m pip check
if ($LASTEXITCODE -ne 0) {
    throw '위 pip check 메시지에서 누락된 의존성이나 버전 충돌을 확인하세요.'
}

# 4. 현재 브랜치와 작업 폴더 변경 확인
git status
```

## 8. 작업 종료 전 확인 사항

```powershell
git status --short
git diff --stat
git diff --cached --stat
if (Get-Command deactivate -ErrorAction SilentlyContinue) {
    deactivate
}
```

- `git status --short`에서 새 파일을 포함한 변경 목록을 확인합니다. `git diff --stat`은 아직 스테이징하지 않은 변경을, `git diff --cached --stat`은 스테이징한 변경을 요약합니다.
- 터미널 작업이 끝났다면 가상환경을 비활성화합니다.
- 터미널 출력이나 스크린샷을 공유하기 전에 사용자 경로, 원격 주소, 인증 정보, API 키와 비밀번호가 노출되는지 확인합니다. 내부 제공 자료는 허용 범위를 확인하고, 외부 공유가 제한된 자료는 로컬에서만 취급합니다. 가상환경과 민감정보는 Git 저장 대상에서 제외합니다.
