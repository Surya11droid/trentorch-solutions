def minimum_risk_class(posteriors, cost_matrix):
    n = len(posteriors)

    risks = []

    for j in range(n):
        risk = 0

        for i in range(n):
            risk += posteriors[i] * cost_matrix[i][j]

        risks.append(risk)

    return int(min(range(n), key=lambda j: risks[j]))
