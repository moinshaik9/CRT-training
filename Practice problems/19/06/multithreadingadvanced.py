from concurrent.futures import ThreadPoolExecutor

def square(num):
    return num * num

with ThreadPoolExecutor(max_workers=3) as executor:

    results = executor.map(square, [1, 2, 3, 4, 5])

    print(list(results))