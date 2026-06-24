def lcs(X, Y):
    """Computes the length and the sequence of the LCS."""
    m, n = len(X), len(Y)
    
    # Build DP table
    c = [[0] * (n + 1) for _ in range(m + 1)]
    b = [[None] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i-1] == Y[j-1]:
                c[i][j] = c[i-1][j-1] + 1
                b[i][j] = "diag"
            elif c[i-1][j] >= c[i][j-1]:
                c[i][j] = c[i-1][j]
                b[i][j] = "up"
            else:
                c[i][j] = c[i][j-1]
                b[i][j] = "left"
                
    return c[m][n], _traceback(b, X, m, n)

def _traceback(b, X, i, j):
    """Helper function to reconstruct the subsequence."""
    if i == 0 or j == 0:
        return ""
    if b[i][j] == "diag":
        return _traceback(b, X, i-1, j-1) + X[i-1]
    elif b[i][j] == "up":
        return _traceback(b, X, i-1, j)
    else:
        return _traceback(b, X, i, j-1)

def lcs_length_only(X, Y):
    """Returns LCS length using optimized O(min(m,n)) space."""
    if len(X) < len(Y):
        X, Y = Y, X
        
    prev = [0] * (len(Y) + 1)
    
    for ch in X:
        curr = [0] * (len(Y) + 1)
        for j, d in enumerate(Y, 1):
            if ch == d:
                curr[j] = prev[j-1] + 1
            else:
                curr[j] = max(prev[j], curr[j-1])
        prev = curr
        
    return prev[len(Y)]

# --- Testing the Code ---
if __name__ == "__main__":
    X, Y = "ABCBAB", "BDCABA"
    
    # Test standard LCS
    length, seq = lcs(X, Y)
    print(f"Sequences: '{X}' and '{Y}'")
    print(f"Standard LCS length: {length}") 
    print(f"Standard LCS sequence: {seq}") 
    
    # Test space-optimized LCS
    opt_length = lcs_length_only(X, Y)
    print(f"Optimized LCS length: {opt_length}")