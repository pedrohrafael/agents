# Calculate the first 10,000 terms of the series 1 - 1/3 + 1/5 - 1/7 + ...
n_terms = 10000
total_sum = 0.0

for i in range(n_terms):
    term = (-1) ** i / (2 * i + 1)  # Calculate the term based on the index
    total_sum += term  # Add the term to the total sum

# Multiply the result by 4
result = total_sum * 4

print(result)
