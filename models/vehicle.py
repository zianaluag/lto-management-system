from dataclasses import dataclass


@dataclass
class Vehicle:
    plate_no: str
    engine_no: str | None = None
    chassis_no: str | None = None
    vehicle_type: str | None = None
    make: str | None = None
    model: str | None = None
    year: int | None = None
    color: str | None = None
    owner_id: int | None = None

    def __str__(self):
        return (
            f"-----\n"
            f"Plate No: {self.plate_no}\tType: {self.vehicle_type}\n"
            f"Engine No: {self.engine_no}\tChassis No: {self.chassis_no}\n"
            f"Make: {self.make}\tModel: {self.model}\n"
            f"Year: {self.year}\tColor: {self.color}\n"
            f"Owner ID: {self.owner_id}"
        )