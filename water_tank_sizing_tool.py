# Notes: demand in litres per person per day (LPD).
# WHO basic access is 50 LPD; 135 LPD is a common urban norm.
# Autonomy days cover supply interruptions and tanker delays.
# Safety factor allows for guests, leaks and peak days.
# Always check roof load: 1,000 litres weighs about 1 tonne.
# Standard sizes avoid custom fabrication cost.
"""Water tank sizing from demand, autonomy and standard sizes."""
import math
from dataclasses import dataclass

STANDARD_SIZES = [500,750,1000,1500,2000,3000,5000,7500,10000,15000,20000,30000,50000]
USE_LPD = {"drinking_cooking":10,"bathing":55,"toilet":45,"laundry":20,"cleaning":15,"garden":20}

@dataclass
class Building:
    occupants: int
    uses: tuple = tuple(USE_LPD)
    autonomy_days: float = 2.0
    safety_factor: float = 1.15
    @property
    def per_capita_lpd(self): return sum(USE_LPD[u] for u in self.uses)
    @property
    def daily_demand(self): return self.occupants * self.per_capita_lpd
    @property
    def required_litres(self):
        return self.daily_demand * self.autonomy_days * self.safety_factor

def recommend(required):
    for size in STANDARD_SIZES:
        if size >= required:
            return size
    return math.ceil(required / 10000) * 10000

def fill_time_hours(litres, inflow_lpm):
    return litres / inflow_lpm / 60.0

def full_weight_kg(litres, tank_weight_kg=0.0):
    return litres * 1.0 + tank_weight_kg  # 1 litre of water ~ 1 kg

def cylinder_height_m(litres, diameter_m):
    volume_m3 = litres / 1000.0
    return volume_m3 / (math.pi * (diameter_m / 2) ** 2)

def report(name, building, inflow_lpm=20.0):
    req, size = building.required_litres, recommend(building.required_litres)
    print(f"\n{name}: {building.occupants} occupants, {building.per_capita_lpd} L/person/day")
    print(f"  Daily demand: {building.daily_demand:,.0f} L")
    print(f"  Required ({building.autonomy_days} days, x{building.safety_factor} safety): {req:,.0f} L")
    print(f"  Recommended standard tank: {size:,} L")
    print(f"  Fill time at {inflow_lpm} L/min: {fill_time_hours(size, inflow_lpm):.1f} h")
    print(f"  Full weight: {full_weight_kg(size):,.0f} kg")
    print(f"  Height if 2.0 m diameter: {cylinder_height_m(size, 2.0):.2f} m")
    return size

def main():
    print("Water Tank Sizing Tool")
    print("Per-capita uses (litres/day):", ", ".join(f"{k}={v}" for k, v in USE_LPD.items()))
    report("Family home", Building(occupants=5, autonomy_days=2))
    report("Small apartment block", Building(occupants=40, autonomy_days=1.5))
    report("School hostel", Building(occupants=200, autonomy_days=1, safety_factor=1.25))
    report("Drinking-only reserve", Building(occupants=5, uses=("drinking_cooking",), autonomy_days=7))

if __name__ == "__main__":
    main()
