"""第 8 讲：经典与修改后的 Gram–Schmidt 编程练习。

输入 data/matrix.csv 是 2026-11-15 对话中助手自拟的三列手算矩阵。
每行对应矩阵的一行，无表头；不是教材原题或真实观测数据。
助手准备读取、数组和提示；核心循环待学习者填写。
今天先处理这一个实数满列秩输入，完成核对后转数值分析。
"""

from pathlib import Path

import numpy as np


path = Path(__file__).parent / "data" / "matrix.csv"
A = np.loadtxt(path, delimiter=",", dtype=float)
m, n = A.shape

print("A:")
print(A)
print("A.shape:", A.shape)

# 经典版：Q 的每一列存一个 q，R 存投影系数与剩余向量的长度。
Q = np.zeros((m, n))
R = np.zeros((n, n))

# 在这里填写经典版循环。
# Python 下标从 0 开始：A[:, j] 取第 j+1 列，Q[:, i] 取第 i+1 列。
# 每轮从 A[:, j].copy() 开始，避免原地更新修改原始输入。
# 投影系数使用原始列 A[:, j]；实数向量的内积用 @。
# 减完前面所有方向的投影后，再求长度并单位化。
for j in range(n):
    V = A[:,j].copy()
    for i in range(j):
        R[i,j] = Q[:,i]@A[:,j]
        V = V - R[i,j]*Q[:,i]
    R[j, j] = np.linalg.norm(V)
    Q[:, j] = V / R[j, j]

print("Q:")
print(Q)
print("R:")
print(R)


# 经典版通过后，再添加修改版；工作矩阵从 A.copy() 开始。
# 每得到一个单位方向，就更新所有后续列。

# 复制整个矩阵，后续更新不会修改原始 A
V = A.copy()

Q_mgs = np.zeros((m, n))
R_mgs = np.zeros((n, n))

for i in range(n):
    # 把当前剩余列单位化，得到 q_i
    R_mgs[i, i] = np.linalg.norm(V[:, i])
    Q_mgs[:, i] = V[:, i] / R_mgs[i, i]

    # 用 q_i 更新所有后续列
    for j in range(i + 1, n):
        R_mgs[i, j] = Q_mgs[:, i] @ V[:, j]
        V[:, j] = V[:, j] - R_mgs[i, j] * Q_mgs[:, i]

print("修改版 Q:")
print(Q_mgs)
print("修改版 R:")
print(R_mgs)

# 检查两种算法
print("经典版正交误差:", np.max(np.abs(Q.T @ Q - np.eye(n))))
print("经典版重构误差:", np.max(np.abs(Q @ R - A)))

print("修改版正交误差:", np.max(np.abs(Q_mgs.T @ Q_mgs - np.eye(n))))
print("修改版重构误差:", np.max(np.abs(Q_mgs @ R_mgs - A)))
# 每种算法完成后检查：
# np.max(np.abs(Q.T @ Q - np.eye(n)))
# np.max(np.abs(Q @ R - A))
# 本输入的检查阈值为 1e-12；尚未实现算法时不运行这些验收。
