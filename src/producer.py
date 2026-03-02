import json, os, datetime, random

EVENTS_MOCK = [
    {"event_type": "SALE", "product_id": "P001", "qty": 2, "price": 150.00, "region": "SP"},
    {"event_type": "SALE", "product_id": "P002", "qty": 1, "price": 89.99, "region": "RJ"},
    {"event_type": "RETURN", "product_id": "P001", "qty": 1, "price": 150.00, "region": "SP"},
    {"event_type": "SALE", "product_id": "P003", "qty": 5, "price": 45.00, "region": "MG"},
    {"event_type": "CLICK", "product_id": "P002", "qty": 0, "price": 0, "region": "SP"},
    {"event_type": "SALE", "product_id": "P001", "qty": 3, "price": 150.00, "region": "RS"},
]

def produce_events() -> list:
    """Simula produção de eventos para o Kafka."""
    events = []
    for e in EVENTS_MOCK:
        event = {
            **e,
            "event_id": f"EVT-{random.randint(1000,9999)}",
            "timestamp": datetime.datetime.now().isoformat(),
            "topic": f"events.{e['event_type'].lower()}"
        }
        events.append(event)
        print(f"📤 Publicado → {event['topic']}: {event['event_type']} | {event['product_id']}")
    return events

if __name__ == "__main__":
    produce_events()
