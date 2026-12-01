def loyal_customers(buyers, min_orders):
    normalized = []
    result = []

    for b in buyers:
        normalized.append(b.strip().upper())

    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)

    result.sort()

    return result

def loyal_customers_fast(buyers, min_orders):
    normalized = []
    result = []

    for b in buyers:
        normalized.append(b.strip().upper())

    normalized.sort()

    i = 0

    while i < len(normalized):
        j = i + 1

        while j < len(normalized) and normalized[j] == normalized[i]:
            j += 1

        count = j - i

        if count >= min_orders:
            result.append(normalized[i])

        i = j

    return result

if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH01"], 2, ["KH01"]),

        (["KH01", "kh01 ", " KH01"], 2, ["KH01"]),

        (["KH09", "KH02", "KH09", "KH02"], 1,
         ["KH02", "KH09"]),

        (["KH01", "KH02"], 2, []),

        ([], 2, []),

        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"],
         2, ["KH01", "KH03"])
    ]

    for i in range(len(test_cases)):
        buyers, min_orders, expected = test_cases[i]

        original = buyers.copy()

        result1 = loyal_customers(buyers, min_orders)
        result2 = loyal_customers_fast(buyers, min_orders)

        print("Bộ", i + 1)
        print("Kết quả đúng:", expected)
        print("Hàm 1:", result1)
        print("Hàm 2:", result2)

        if result1 == expected and result2 == expected and buyers == original:
            print("PASS")
        else:
            print("FAIL")

        print("--------------------")