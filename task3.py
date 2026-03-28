def analyze_methods(data:list) -> dict:
    """

    :param data: Список зі словниками, що містять дані для налізу методів розв'язання диференціальних рівнянь.
    :return: Словник, де ключ - метод розв'язування, а значення - словник зі збіркою статистичних показників: max_error, total_time_ms, iterations_count.
    """
    out = {}
    #заповнимо out шаблонними даними
    for entry in data:
        out[entry["method"]] = {"max_error" : -1, "total_time_ms" : 0, "iterations_count" : 0}
    # тепер реальне заповнення
    for entry in data:
        if entry["error"] > out[entry["method"]]["max_error"]:
                out[entry["method"]]["max_error"] = entry["error"]

        out[entry["method"]]["total_time_ms"] += entry["time_ms"]

        out[entry["method"]]["iterations_count"] += 1

    return out

experiments_data = [
{"method": "Euler", "iteration": 1, "error": 0.15, "time_ms": 1.2},
{"method": "Runge-Kutta", "iteration": 1, "error": 0.01, "time_ms": 3.5},
{"method": "Euler", "iteration": 2, "error": 0.18, "time_ms": 1.3},
{"method": "Runge-Kutta", "iteration": 2, "error": 0.008, "time_ms": 3.6},
{"method": "Euler", "iteration": 3, "error": 0.22, "time_ms": 1.2},
{"method": "Newton", "iteration": 1, "error": 0.05, "time_ms": 2.1}
]

analysis_results = analyze_methods(experiments_data)
for key in analysis_results:
    print(f"{key}: {analysis_results[key]}")