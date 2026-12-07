import json
import azure.functions as func


def main(req: func.HttpRequest, counter_in, counter_out) -> func.HttpResponse:
    # Read the saved count. First visit ever: start at 0.
    count = 0
    if counter_in:
        docs = json.loads(counter_in)
        if docs:
            count = docs[0].get("count", 0)

    # Add 1 and save it back to Cosmos DB.
    count += 1
    counter_out.set(func.Document.from_json(
        json.dumps({"id": "visitor-count", "count": count})
    ))

    return func.HttpResponse(
        json.dumps({"count": count}),
        mimetype="application/json"
    )
