def parse_price(text):
    return float(text.split("$")[-1].strip())