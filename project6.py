def multiply_one_iteration(n, m):
    if m < 0:
        n = -n
        m = -m
    
    result = 0
    
    for _ in range(m):
        result += n
    return result

def multiply_n_iterations_recursive(n, m, current_sum=0, iterations_left=None):
    if iterations_left is None:
        if m < 0:
            n = -n
            iterations_left = -m
        else:
            iterations_left = m
            
    if iterations_left <= 0:
        return current_sum
    else:
        return multiply_n_iterations_recursive(n, m, current_sum + n, iterations_left - 1)

N_val = 5
M_val = 6

print(f"Multiplying N={N_val} by M={M_val}")
result_one_iter = multiply_one_iteration(N_val, M_val)
result_n_iter = multiply_n_iterations_recursive(N_val, M_val)

print(f"Result (One Iteration):   {result_one_iter}")
print(f"Result (N Iterations):    {result_n_iter}")
print("-" * 20)

N_neg = -4
M_neg = 3

print(f"Multiplying N={N_neg} by M={M_neg}")
result_neg_one_iter = multiply_one_iteration(N_neg, M_neg)
result_neg_n_iter = multiply_n_iterations_recursive(N_neg, M_neg)

print(f"Result (One Iteration):   {result_neg_one_iter}")
print(f"Result (N Iterations):    {result_neg_n_iter}")
print("-" * 20)

N_val_2 = 2
M_neg_2 = -7

print(f"Multiplying N={N_val_2} by M={M_neg_2}")
result_neg_m_one_iter = multiply_one_iteration(N_val_2, M_neg_2)
result_neg_m_n_iter = multiply_n_iterations_recursive(N_val_2, M_neg_2)

print(f"Result (One Iteration):   {result_neg_m_one_iter}")
print(f"Result (N Iterations):    {result_neg_m_n_iter}")
print("-" * 20)