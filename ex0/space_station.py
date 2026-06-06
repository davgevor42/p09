from pydantic import BaseModel, Field
from pydantic import ValidationError, NaiveDatetime

class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge = 1, le = 20)
    power_level: float = Field(ge = 0.0, le = 100.0)
    oxygen_level: float = Field(ge = 0.0, le = 100.0)
    last_maintenance: NaiveDatetime
    is_operational: bool = True
    notes: str | None = Field(default = None, le = 200)

if __name__ == "__main__":
    try:
        print("Space Station Data Validation")
        print("========================================")
        s = SpaceStation(
            station_id = "ID: ISS001",
            name = "International Space Station",
            crew_size = 6,
            power_level = 86.5,
            oxygen_level = 92.3,
            last_maintenance = "2026-06-06T12:00:00",
            is_operational = True
        )
        print("Valid station created:")
        print(f"ID: {s.station_id}")
        print(f"Name: {s.name}")
        print(f"Crew: {s.crew_size} people")
        print(f"Power: {s.power_level}%")
        print(f"Oxyhen: {s.oxygen_level}%")
        if s.is_operational:
            print(f"Status: Operational")
        else:
            print(f"Status: Not Operational")
        print("\n========================================")
        invalid = SpaceStation(
            station_id = "ID: ISS001",
            name = "International Space Station",
            crew_size = 25,
            power_level = 86.5,
            oxygen_level = 92.3,
            last_maintenance = "2026-06-06T12:00:00",
            is_operational = True
        )
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(error["msg"])