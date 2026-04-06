class CalendarTool:
    def __init__(self):
        self.events = []

    def schedule(self, title, time):
        self.events.append({"title": title, "time": time})
        return {"status": "scheduled", "event": title}


class CRMTool:
    def __init__(self):
        self.tickets = {}

    def create_ticket(self, email_id, issue):
        self.tickets[email_id] = issue
        return {"status": "ticket_created"}
