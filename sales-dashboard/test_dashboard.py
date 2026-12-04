from dashboard import render, summarise

data = summarise([
    {"date": "2026-01-02", "product": "<b>", "quantity": "2", "price": "10"},
    {"date": "2026-01-01", "product": "Pen", "quantity": "1", "price": "50"},
])
assert data["revenue"] == 70 and data["units"] == 3
assert data["days"][0][0] == "2026-01-01" and data["products"][0][0] == "Pen"
assert "&lt;b&gt;" in render(data), "product names must be escaped"
assert "Best seller" in render(summarise([])), "empty file must still render"
try:
    summarise([{"date": "2026-01-01", "product": "Pen", "quantity": "x", "price": "1"}])
except ValueError as error:
    assert "line 2" in str(error)
else:
    raise AssertionError("bad quantity was accepted")
print("ok")
