from pydantic import BaseModel, Field
from pydantic import ValidationError, NaiveDatetime, model_validator
from enum import Enum


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length = 3, max_length = 10)
    name: str = Field(min_length = 2, max_length = 50)
    rank: Rank
    age: int = Field(ge = 18, le = 80)
    specialization: str = Field(min_length = 3, max_length = 30)
    years_experience: int = Field(ge = 0, le = 50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length = 5, max_length = 15)
    mission_name: str = Field(min_length = 3, max_length = 100)
    destination: str = Field(min_length = 3, max_length = 50)
    launch_date: NaiveDatetime
    duration_days: int = Field(ge = 1, le = 3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge = 1.0, le = 10000.0)

    @model_validator(mode = 'after')
    def mission_validator(self) -> SpaceMission:
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        if not any(member.rank in ["commander", "captain"] for member in self.crew):
            raise ValueError("Mission must have at least one Commander or Captain")
        if self.duration_days > 365:
            experienced_count = sum(1 for member in self.crew if member.years_experience >= 5)
            xp_percentage = (experienced_count / len(self.crew)) * 100
            if xp_percentage < 50.0:
                raise ValueError("Long missions (> 365 days) need 50% experienced crew (5+ years)")
        if any(member.is_active is False for member in self.crew):
            raise ValueError("All crew members must be active")
        return self


if __name__ == "__main__":
    try:
        print("Space Mission Crew Validation")
        print("========================================")
        m1 = CrewMember(
            member_id = "m_1",
            name = "Sarah Connor",
            rank = "commander",
            age = 30,
            specialization = "Mission Command",
            years_experience = 7,
            is_active = True
        )

        m2 = CrewMember(
            member_id = "m_2",
            name = "John Smith",
            rank = "lieutenant",
            age = 25,
            specialization = "Navigation",
            years_experience = 5,
            is_active = True
        )

        m3 = CrewMember(
            member_id = "m_3",
            name = "Alice Johnson",
            rank = "officer",
            age = 35,
            specialization = "Engineering",
            years_experience = 10,
            is_active = True
        )

        mission = SpaceMission(
            mission_id = "M2024_MARS",
            mission_name = "Mars Colony Establishment",
            destination = "Mars",
            launch_date = "2026-06-06T12:00:00",
            duration_days = 900,
            crew = [m1, m2, m3],
            budget_millions = 2500.0
        )
        print("Valid mission created:")
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print(f"Crew members:")
        for i in mission.crew:
            print(f"- {i.name} ({i.rank.value}) - {i.specialization}")
        print("\n========================================")
        invalid = SpaceMission(
            mission_id = "M2024_MARS",
            mission_name = "Mars Colony Establishment",
            destination = "Mars",
            launch_date = "2026-06-06T12:00:00",
            duration_days = 900,
            crew = [m2, m3],
            budget_millions = 2500.0
        )
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(error["msg"].removeprefix("Value error, "))