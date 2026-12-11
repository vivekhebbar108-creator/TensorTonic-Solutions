import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    if not A or not A[0]:
        return np.empty(0,0)

    rows,cols=len(A),len(A[0])
    dtype=np.asarray(A).dtype
    result=np.empty((cols,rows),dtype=dtype)

    for i in range(rows):
        for j in range(cols):
            result[j,i]=A[i][j]

    return result        
