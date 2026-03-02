import json, datetime

def process_event(event: dict) -> dict:
    """Processa evento consumido do Kafka."""
    event_type = event.get("event_type")
    processed = {**event, "processed_at": datetime.datetime.now().isoformat()}

    if event_type == "SALE":
        processed["revenue"] = round(event["qty"] * event["price"], 2)
        processed["processed_action"] = "REVENUE_COMPUTED"
    elif event_type == "RETURN":
        processed["revenue"] = round(-event["qty"] * event["price"], 2)
        processed["processed_action"] = "RETURN_REGISTERED"
    elif event_type == "CLICK":
        processed["revenue"] = 0
        processed["processed_action"] = "CLICK_TRACKED"
    else:
        processed["processed_action"] = "UNKNOWN_EVENT"

    return processed

def consume_events(events: list) -> list:
    results = []
    for event in events:
        processed = process_event(event)
        results.append(processed)
        print(f"📥 Consumido: {processed['event_type']} | Receita: R${processed.get('revenue', 0)}")
    return results

if __name__ == "__main__":
    from producer import produce_events
    events = produce_events()
    print("\n--- Consumindo eventos ---")
    consume_events(events)
