from formatter import format_result


def add(a: int, b: int) -> str:
    result = a + b
    return format_result("sum", result)


def multiply(a: int, b: int) -> str:
    result = a * b
    return format_result("product", result)
