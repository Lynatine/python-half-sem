from concurrent.futures import ProcessPoolExecutor
from common import benchmark, FAST

def simulate(city):
    population, infected = city
    # Простая дискретная модель: новые заражения среди восприимчивых.
    for _ in range(1000):
        infected += 0.02 * infected * (population - infected) / population
    return round(infected)

def parallel(cities):
    with ProcessPoolExecutor(max_workers=4) as executor:
        return list(executor.map(simulate, cities))

if __name__ == "__main__":
    for count in (4, 20, 100 if FAST else 1000):
        cities = [(10000 + i * 100, 5 + i) for i in range(count)]
        print("Населенных пунктов:", count)
        a, t1 = benchmark("Последовательно", lambda: list(map(simulate, cities)))
        b, t2 = benchmark("Параллельно", lambda: parallel(cities))
        assert a == b
        print("Первые результаты:", a[:4], "ускорение:", t1/t2)
