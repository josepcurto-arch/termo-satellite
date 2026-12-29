import numpy as np

solar_const = 1361.0 # W/m^2
stefan_boltzmann_const = 5.670374419e-8 # W/m^2K^4
mu = 3.986004418e14 # (G*M) in m^3/s^2
earth_radius = 6.371e6 # m
earth_mass = 5.972e24 # kg
# Circular orbit with altitude of 400 km
# 1U Cubesat with mass of 1 kg
air_density_orbital = 1.225e-12  # Not considered in this model, but included for completeness
altitude = 400e3  # 400 km
orbital_radius = earth_radius + altitude  # m
mass = 1.0  # kg
surface_total = 6*0.1*0.1 # m2
surface_projected = surface_total / 4 # m2
orbital_period = 2*np.pi * np.sqrt((orbital_radius)**3 / (mu))  # seconds


albedo = 0.3 
q_ir = 240 # W/m^2 IR radiation from Earth
esp_heat = 900 # J/kgK specific heat capacity of the satellite material
absorptivity = 0.7 # Absorptivity of the satellite surface
emissivity = 0.9 # Emissivity of the satellite surface
look_factor = 0.5 * (1 - np.sqrt(1 - (earth_radius/orbital_radius)**2)) # View factor for Earth from satellite
Q_internal = 0 # W Internal heat generation (assumed negligible)
temp_0 = 300 # K Initial temperature of the satellite
n_orbits = 20 # number of orbits to simulate
total_time = n_orbits * orbital_period # seconds Total
delta_t = 1 # seconds Time step for simulation

N = int(total_time / delta_t)  # Number of time steps
temperatures = np.zeros(N+1)  # Array to store temperatures at each time step
temperatures[0] = temp_0  # Set initial temperature

times = np.linspace(0, total_time, N+1)  # Time array for plotting

def solar_heat():
    """Heat absorbed from direct sunlight, Q_solar (W)."""
    Q_solar = solar_const * absorptivity * surface_projected
    return Q_solar

def earth_ir_heat():
    """Heat absorbed from Earth's IR radiation, Q_earth_ir (W)."""
    Q_earth_ir = q_ir * look_factor * surface_total * emissivity
    return Q_earth_ir

def radiated_heat(temperature):
    """Heat radiated by the satellite to space, Q_rad (W), at a temperature in kelvin."""
    Q_rad = emissivity * stefan_boltzmann_const * surface_total * temperature**4
    return Q_rad

def temperature_change(Q_net):
    """Temperature change (K) over one time step for a net heat flow Q_net (W)."""
    delta_temp = (Q_net * delta_t) / (mass * esp_heat)
    return delta_temp


# Loop over each time step to calculate the temperature change
for i in range(N):
    # Calculate the heat absorbed from the Sun
    Q_solar = solar_heat()

    # Calculate the heat absorbed from Earth's IR radiation
    Q_earth_ir = earth_ir_heat()

    # Total heat absorbed
    Q_absorbed = Q_solar + Q_earth_ir + Q_internal

    # Heat radiated away
    Q_rad = radiated_heat(temperatures[i])

    # Net heat change
    Q_net = Q_absorbed - Q_rad

    # Temperature change using specific heat capacity
    delta_temp = temperature_change(Q_net)

    # Update temperature for the next time step
    temperatures[i+1] = temperatures[i] + delta_temp


print("Final temperature after {} orbits: {:.2f} K".format(n_orbits, temperatures[-1]))