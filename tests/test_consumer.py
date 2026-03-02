import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))
from consumer import process_event

SALE_EVENT = {"event_type": "SALE", "product_id": "P1", "qty": 3, "price": 100.0}
RETURN_EVENT = {"event_type": "RETURN", "product_id": "P1", "qty": 1, "price": 100.0}
CLICK_EVENT = {"event_type": "CLICK", "product_id": "P1", "qty": 0, "price": 0}

def test_sale_revenue_calculated():
    r = process_event(SALE_EVENT)
    assert r["revenue"] == 300.0

def test_return_revenue_negative():
    r = process_event(RETURN_EVENT)
    assert r["revenue"] == -100.0

def test_click_revenue_zero():
    r = process_event(CLICK_EVENT)
    assert r["revenue"] == 0

def test_processed_at_added():
    r = process_event(SALE_EVENT)
    assert "processed_at" in r

def test_unknown_event_handled():
    r = process_event({"event_type": "UNKNOWN", "qty": 0, "price": 0})
    assert r["processed_action"] == "UNKNOWN_EVENT"
