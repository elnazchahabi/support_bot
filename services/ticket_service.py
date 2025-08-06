import json
from datetime import datetime
import os

TICKETS_FILE = "data/tickets.json"
def save_ticket(user_id, message, category="عمومی"):
    os.makedirs("data", exist_ok=True)
    ticket = {
        "user_id": user_id,
        "message": message,
        "category": category,
        "timestamp": datetime.now().isoformat()
    }

    tickets = []
    if os.path.exists(TICKETS_FILE):
        try:
            with open(TICKETS_FILE, "r") as f:
                tickets = json.load(f)
        except json.JSONDecodeError:
            tickets = []  # فایل خراب بود، لیست خالی بده

    ticket_id = len(tickets) + 1
    ticket["id"] = ticket_id
    tickets.append(ticket)

    with open(TICKETS_FILE, "w") as f:
        json.dump(tickets, f, indent=2)

    return ticket_id
