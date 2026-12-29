

def format_rates(rates: dict[str, float], codes: list[str], base: str) -> str:
    lines = [f"Official NBU rates in {base}", ""]
    for code in codes:
        value = rates[code]/rates[base]
        lines.append(f"1 {code} = {value:.4f} {base}")
    return "\n".join(lines)


if __name__ == "__main__":
    test_rates = {"UAH": 1.0, "EUR": 50.0, "USD": 40.0, "NOK": 5.0}
    print(format_rates(test_rates, ["USD", "NOK"], "EUR"))
