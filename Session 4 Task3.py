import numpy as np 

hour = np.random.randint(6,24,500)
distance_km = np.random.rand(500) * 24 + 1 
wait_min = np.random.randint(0,16,500)
sugar_level = np.random.randint(0,4,500)

Long_trip = distance_km > 15 

short_trip = distance_km <= 3 

no_wait = wait_min == 0

surged = sugar_level !=0

peak_hour = np.logical_or(
    np.logical_and(hour >= 8 , hour <= 10),
    np.logical_and(hour >=18 , hour <=20)
)

print(f"Long Trips:",Long_trip.sum())

print(f"Short trip:",short_trip.sum())

print(f"no wait trips:",no_wait.sum())

print(f"Peak hour trips:",peak_hour.sum())

long_not_peak = np.logical_and(
    Long_trip,
    np.logical_not(peak_hour)
)

print(f"long trips outside peak hours:",long_not_peak.sum())