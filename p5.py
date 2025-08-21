# Base class (optional for common attributes)
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Member class
class Member(Person):
    total_members = 0  # Class variable

    def __init__(self, name, age):
        super().__init__(name, age)
        self.sessions = []
        Member.total_members += 1

    def register_sessions(self, *sessions):
        self.sessions.extend(sessions)
        return f"{self.name} registered for sessions: {', '.join(sessions)}"

    @classmethod
    def get_total_members(cls):
        return f"Total registered members: {cls.total_members}"

# Trainer class
class Trainer(Person):
    def __init__(self, name, age, specialty):
        super().__init__(name, age)
        self.specialty = specialty

    def assign(self):
        return f"Trainer {self.name} ({self.specialty}) assigned."

# Schedule class
class Schedule:
    def __init__(self, session_name, time_slot):
        self.session_name = session_name
        self.time_slot = time_slot

    def get_details(self):
        return f"{self.session_name} at {self.time_slot}"

# Subscription class
class Subscription:
    def __init__(self, member, trainer, *schedule_objs):
        self.member = member
        self.trainer = trainer
        self.schedules = schedule_objs

    def book_slot(self):
        schedule_details = "\n  ".join([s.get_details() for s in self.schedules])
        return (
            f"Booking Confirmation:\n"
            f"Member: {self.member.name}\n"
            f"Trainer: {self.trainer.name} ({self.trainer.specialty})\n"
            f"Sessions:\n  {schedule_details}"
        )
