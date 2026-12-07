import numpy as np


def gf2_rank(M):
  """GF(2) 위에서의 행렬 랭크 계산 (임의의 CSS 코드에 공용으로 사용 가능)"""
  A = (M.copy() % 2).astype(int)
  rows, cols = A.shape
  r = 0
  for c in range(cols):
    pivot = next((i for i in range(r, rows) if A[i, c] == 1), None)
    if pivot is None:
      continue
    A[[r, pivot]] = A[[pivot, r]]
    for i in range(rows):
      if i != r and A[i, c] == 1:
        A[i] ^= A[r]
    r += 1
  return r


def evaluate_decoding(e_x, e_hat, H_x, H_z):
  """열벡터 e_x(실제 오류), e_hat(추정 오류)에 대해 디코딩 결과 판별"""
  r = (e_x ^ e_hat) % 2  # 남은 오류 (열벡터, n x 1)

  # 1) 신드롬이 0으로 해소됐는지 확인
  if np.any((H_z @ r) % 2 != 0):
    return "실패: 신드롬 불일치 (코드 공간으로 못 돌아옴)"

  # 2) 고전 기준 체크
  if np.all(r == 0):
    return "성공: 완벽 복구 (고전 O, 양자 O)"

  # 3) 양자 축퇴성 체크: r^T가 H_x의 행공간(스테빌라이저)에 속하는가?
  if gf2_rank(np.vstack([H_x, r.T])) == gf2_rank(H_x):
    return "성공: 축퇴성(Degeneracy)! 남은 오류가 X-스테빌라이저 (고전 X, 양자 O)"
  else:
    return "실패: 논리 오류(Logical X Error)! (고전 X, 양자 X)"


# Steane [[7, 1, 3]] (= 고전 Hamming [7, 4, 3])
H = np.array([
    [1, 0, 1, 0, 1, 0, 1],
    [0, 1, 1, 0, 0, 1, 1],
    [0, 0, 0, 1, 1, 1, 1],
])
H_x = H_z = H

# 0) 아벨군(교환) 조건 확인: H_x @ H_z.T == 0 (mod 2)
print("아벨군 만족 여부:", np.all((H_x @ H_z.T) % 2 == 0))

# 실제 오류: 1번 큐비트 X 오류 (열벡터: 7 x 1)
e_x = np.array([[1], [0], [0], [0], [0], [0], [0]])
s_z = (H_z @ e_x) % 2
print("측정된 신드롬 s_z:\n", s_z.T)

# 아까 본 3가지 디코더 추정 케이스
cases = {
    "케이스1 (정확 일치)": np.array([[1], [0], [0], [0], [0], [0], [0]]),
    "케이스2 (축퇴 오류)": np.array([[0], [0], [1], [0], [1], [0], [1]]),
    "케이스3 (논리 오류)": np.array([[0], [1], [1], [0], [0], [0], [0]]),
}

for name, e_hat in cases.items():
  print(f"{name} -> {evaluate_decoding(e_x, e_hat, H_x, H_z)}")