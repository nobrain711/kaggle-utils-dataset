🌐 언어 선택

- 🇺🇸 [English](../../docs/en/architecture.md)
- 🇰🇷 [한국어](../../docs/kr/architecture.md)
- [main](../../README.md)

# kaggle-utils-dataset (0.1.0b1)

[![PyPI
version](https://img.shields.io/pypi/v/kaggle-utils-dataset)](https://pypi.org/project/kaggle-utils-dataset/)
[![License:
MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Status](https://img.shields.io/badge/status-beta-orange)
[![GitHub](https://img.shields.io/badge/GitHub-nobrain711%2Fkaggle--utils--dataset-black)](https://github.com/nobrain711/kaggle-utils-dataset)
[![GitHub
stars](https://img.shields.io/github/stars/nobrain711/kaggle-utils-dataset?style=social)](https://github.com/nobrain711/kaggle-utils-dataset)

ML/DL 및 데이터 분석 워크플로우에서 Kaggle 데이터셋을 확인하고, 다운로드
및 추출하기 위한 경량 유틸리티 패키지입니다.

------------------------------------------------------------------------

## 주요 기능

- 데이터셋 디렉토리 존재 여부 확인 및 포함 파일 목록 조회
- Kaggle CLI를 이용한 데이터셋 다운로드 및 압축 해제
- 환경 변수를 통한 데이터셋 루트 디렉토리 설정
- 노트북 및 로컬 환경에 적합한 가볍고 재사용 가능한 설계

------------------------------------------------------------------------

## 요구 사항

- Python 3.10 이상
- Kaggle API 인증 정보(`kaggle.json`) 설정 완료

> `kaggle` 패키지는 의존성으로 자동 설치됩니다.

### Kaggle API 토큰 설정 방법

1. Kaggle → Settings → API → Legacy API Credentials → Create Legacy API
   Key 클릭
2. 다운로드된 `kaggle.json` 파일을 아래 경로로 이동

- macOS / Linux / WSL:

``` bash
~/.kaggle/kaggle.json
```

- Windows:

``` powershell
%USERPROFILE%\.kaggle\kaggle.json
```

3. (Unix 계열 시스템에서만)

``` bash
chmod 600 ~/.kaggle/kaggle.json
```

------------------------------------------------------------------------

## 설치 방법

### pip (권장)

#### PyPI에서 설치

``` bash
pip install kaggle-utils-dataset
```

#### 로컬 설치 (일반 모드)

프로젝트 루트에서:

``` bash
pip install .
```

#### 로컬 설치 (Editable 모드 -- 개발용 권장)

프로젝트 루트에서:

``` bash
pip install -e .
```

### uv (빠른 Python 패키지 매니저)

가상 환경 생성:

``` bash
uv venv
```

#### macOS / Linux / WSL:

``` bash
source .venv/bin/activate
```

#### Windows (PowerShell):

``` powershell
.venv\Scripts\Activate.ps1
```

#### 로컬 설치 (일반 모드)

``` bash
uv pip install .
```

#### 로컬 설치 (Editable 모드)

``` bash
uv pip install -e .
```

------------------------------------------------------------------------

## 환경 설정

기본 데이터셋 루트 디렉토리:

``` text
datasets
```

환경 변수를 통해 변경 가능:

#### macOS / Linux:

``` bash
export KAGGLE_INPUT_DIR="datasets"
```

#### Windows (PowerShell):

``` powershell
setx KAGGLE_INPUT_DIR "datasets"
```

> Windows에서 `setx` 실행 후 새 터미널을 열어야 적용됩니다.

------------------------------------------------------------------------

## 사용 방법

### 1️⃣ 로컬 데이터셋 확인

``` python
from kaggle_utils import check

result = check("titanic")

if not result:
    print("데이터셋이 존재하지 않거나 비어 있습니다.")
else:
    print(result)
```

예시 반환값:

``` python
{
    "datasets/titanic": ["train.csv", "test.csv"]
}
```

------------------------------------------------------------------------

### 2️⃣ 데이터셋 다운로드

``` python
from kaggle_utils import download

files = download(owner="heptapod", dataset="titanic")

print(files)
```

데이터셋이 존재하지 않거나 CLI 실행에 실패하면\
`RuntimeError`가 발생합니다.

------------------------------------------------------------------------

## 에러 처리

- `check()` → 데이터셋이 없으면 빈 딕셔너리 `{}` 반환
- `download()` → 실패 시 `RuntimeError` 발생
- Kaggle Notebook 환경은 지원하지 않습니다

------------------------------------------------------------------------

## 프로젝트 구조

    src/
      kaggle_utils/
        __init__.py
        config.py
        check.py
        download.py

------------------------------------------------------------------------

## 설계 철학

- 관심사의 분리 (Separation of Concerns)
- 최소한의 외부 의존성
- 명확한 실패 처리 전략
- 로컬 ML 실험 환경에 최적화된 구조

------------------------------------------------------------------------

## 로드맵

### beta 0.2.0

- download_if_not_exists() 오케스트레이션 헬퍼 추가
- 로깅 기능 지원
- 재시도(Retry) 메커니즘 구현

### beta 0.3.0 (인증 마일스톤)

- Credential 자동 설정 헬퍼 (`init` 명령)
- Downloads 폴더에서 kaggle.json 자동 탐색
- `~/.kaggle/` 경로로 안전한 설치
- Unix 계열 권한 설정 지원
- CLI 기반 인증 검증
- 인증 오류에 대한 명확한 안내

### beta 0.4.0

- 향상된 CLI 경험
- 설정 관리 기능 지원
- 다운로드 워크플로우 안정성 개선
- 확장된 재시도/백오프 전략
- 테스트 커버리지 확대

### 1.0.0

- 안정화된 Public API
- 전체 CLI 통합
- Semantic Versioning 보장
- PyPI 정식 배포

------------------------------------------------------------------------

## 라이선스

MIT 라이선스에 따라 배포됩니다.\
자세한 내용은 [LICENSE](LICENSE)를 참고하세요.
