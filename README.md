# qec-decoder

Quantum Error Correction (QEC) — qLDPC (CSS / Bivariate Bicycle) 코드 분석, 신드롬 기반 Min-Sum BP 디코더, FPGA/RTL 설계 프로젝트.

## 디렉터리 구조

- `src/qec/` : 핵심 Python 모듈 (`gf2.py`, `css_code.py`, `codes.py`, BP 디코더 등)
- `examples/` : 독립 실행 예제 스크립트 (`steane.py` 등)
- `notebooks/` : 공부·실험용 Jupyter 노트북 (`.ipynb`)
- `tests/` : `pytest` 단위 테스트
- `rtl/` : SystemVerilog / Verilog 하드웨어 모듈 및 테스트벤치
