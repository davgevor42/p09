from pydantic import BaseModel, Field
from pydantic import ValidationError, NaiveDatetime, model_validator
from enum import Enum

class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"

class AlienContact(BaseModel):
    contact_id: str = Field(min_length = 5, max_length = 15)
    timestamp: NaiveDatetime
    location: str = Field(min_length = 3, max_length = 100)
    contact_type: ContactType
    signal_strength: float = Field(ge = 0.0, le = 10.0)
    duration_minutes: int = Field(ge = 1, le = 1440)
    witness_count: int = Field(ge = 1, le = 100)
    message_received: str | None = Field(default = None, max_length = 500)
    is_verified: bool = False

    @model_validator(mode = 'after')
    def contact_validator(self) -> 'AlienContact':
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC' (Alien Contact)")
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if self.contact_type == ContactType.TELEPATHIC and self.witness_count < 3:
            raise ValueError("Telepathic contact requires at least 3 witnesses")
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signals (> 7.0) should include received messages")
        return self

if __name__ == "__main__":
    try:
        print("Alien Contact Log Validation")
        print("========================================")
        ac = AlienContact(
            contact_id = "AC_2024_001",
            timestamp = "2026-06-06T12:00:00",
            location = "Area 51, Nevada",
            contact_type = "radio",
            signal_strength = 8.5,
            duration_minutes = 45,
            witness_count = 5,
            message_received = "Greetings from Zeta Reticuli",
            is_verified = False
        )
        print("Valid contact report:")
        print(f"ID: {ac.contact_id}")
        print(f"Type: {ac.contact_type.value}")
        print(f"Location: {ac.location}")
        print(f"Signal: {ac.signal_strength}/10")
        print(f"Duration: {ac.duration_minutes} minutes")
        print(f"Witnesses {ac.witness_count}")
        if ac.message_received:
            print(f"Message: {ac.message_received}")
        print("\n========================================")
        invalid = AlienContact(
            contact_id = "AC_2024_001",
            timestamp = "2026-06-06T12:00:00",
            location = "Area 51, Nevada",
            contact_type = "telepathic",
            signal_strength = 8.5,
            duration_minutes = 45,
            witness_count = 1,
            message_received = "Greetings from Zeta Reticuli",
            is_verified = False
        )
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(error["msg"].removeprefix("Value error, "))