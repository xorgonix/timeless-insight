from skyfield.api import load, Topos
from math import degrees as convert_radians_to_degrees

# Load the JPL ephemeris (using de432t)
eph = load('de432t.bsp')

# Define the zodiac signs for conversion
zodiac_signs = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo',
                'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']

# Function to create an observer using JPL data
def create_observer_jpl(birth_date_time, latitude, longitude):
    ts = load.timescale()
    
    # Split the birth_date_time into date and time parts
    date_part, time_part = birth_date_time.split(" ")
    year, month, day = map(int, date_part.split("/"))
    hour, minute, second = map(int, time_part.split(":"))
    
    observer_time = ts.utc(year, month, day, hour, minute, second)
    observer_location = Topos(latitude_degrees=latitude, longitude_degrees=longitude)
    return observer_time, observer_location

# Function to calculate planetary positions using JPL data
def get_planetary_positions_jpl(observer_time, observer_location):
    planets = {
        'Sun': 'sun',
        'Moon': 'moon',
        'Mercury': 'mercury',
        'Venus': 'venus',
        'Mars': 'mars_barycenter',
        'Jupiter': 'jupiter_barycenter',
        'Saturn': 'saturn_barycenter',
        'Uranus': 'uranus_barycenter',
        'Neptune': 'neptune_barycenter',
        'Pluto': 'pluto_barycenter'
    }
    
    positions = {}
    earth = eph['earth']  # Earth as the reference for observer
    observer = earth + observer_location

    for planet_name, eph_planet in planets.items():
        print(f"------------------------------------------Calculating position for {eph_planet}...")
        planet = eph[eph_planet]  # Get planet from the ephemeris

        # Calculate astrometric position relative to the observer location
        astrometric = observer.at(observer_time).observe(planet)
        apparent = astrometric.apparent()

        # Get ecliptic coordinates (longitude, latitude, and distance)
        ecliptic = apparent.ecliptic_latlon()
        longitude, latitude, distance = ecliptic

        # Store planet position (convert name to capitalize only for display)
        sign, degrees_in_sign = ecliptic_to_zodiac(longitude.radians)
        positions[planet_name.capitalize()] = {
            "sign": sign,
            "degrees": round(longitude.degrees, 2),
            "retrograde": False  # Retrograde calculation can be added later
        }
        print(f"DEBUG: Longitude: {longitude.degrees}, Sign: {sign}, Degrees in Sign: {degrees_in_sign}")

    return positions

# Convert longitude to zodiac sign and degrees
def ecliptic_to_zodiac(longitude_radians):
    degrees = convert_radians_to_degrees(longitude_radians) % 360  # Normalize to 0-360
    sign = zodiac_signs[int(degrees // 30)]
    degrees_within_sign = degrees % 30
    return sign, degrees_within_sign

# Function to calculate planetary aspects
# Tolerances for different aspects (degrees)
CONJUNCTION_TOLERANCE = 1  # Set to very tight tolerance for testing
SQUARE_TOLERANCE = 8         # Typical tolerance for squares
OPPOSITION_TOLERANCE = 9      # Typical tolerance for oppositions
TRINE_TOLERANCE = 7           # Typical tolerance for trines
SEXTILE_TOLERANCE = 5         # Typical tolerance for sextiles
print(f"DEBUG: Conjunction tolerance set to: {CONJUNCTION_TOLERANCE}°")
print(f"DEBUG: Square tolerance set to: {SQUARE_TOLERANCE}°")
print(f"DEBUG: Opposition tolerance set to: {OPPOSITION_TOLERANCE}°")
print(f"DEBUG: Trine tolerance set to: {TRINE_TOLERANCE}°")
print(f"DEBUG: Sextile tolerance set to: {SEXTILE_TOLERANCE}°")


# Function to calculate planetary aspects with a strict tolerance level
# Function to calculate planetary aspects with dynamic tolerances
def calculate_aspects(planetary_positions, tolerances):
    """
    Calculate aspects between planetary positions with dynamic aspect tolerances.
    
    :param planetary_positions: Dictionary of planets and their degrees
    :param tolerances: Dictionary of tolerances for aspects (e.g., conjunction, square, opposition, etc.)
    :return: List of aspects formed between planets
    """
    aspects = []
    planet_names = list(planetary_positions.keys())
    
    # Print the tolerances for debugging
    for aspect_name, tolerance in tolerances.items():
        print(f"DEBUG: {aspect_name.capitalize()} tolerance set to: {tolerance:.2f}°")
    
    for i in range(len(planet_names)):
        for j in range(i + 1, len(planet_names)):
            planet1 = planet_names[i]
            planet2 = planet_names[j]

            # Get the absolute difference in degrees between the two planets
            angle_diff = abs(planetary_positions[planet1]["degrees"] - planetary_positions[planet2]["degrees"])

            # Normalize angle difference to be within 0-180°
            if angle_diff > 180:
                angle_diff = 360 - angle_diff

            # Debug: Print actual angle difference between planets
            print(f"DEBUG: {planet1} and {planet2} angle difference: {angle_diff:.2f}°")

            # Check for conjunction (0°) using the provided tolerance
            if abs(angle_diff - 0) <= tolerances['conjunction']:
                aspects.append((planet1, planet2, 'Conjunction'))
                print(f"DEBUG: {planet1} and {planet2} form a Conjunction at {angle_diff:.2f}°")

            # Check for square (90°) using the provided tolerance
            if abs(angle_diff - 90) <= tolerances['square']:
                aspects.append((planet1, planet2, 'Square'))
                print(f"DEBUG: {planet1} and {planet2} form a Square at {angle_diff:.2f}°")

            # Check for opposition (180°) using the provided tolerance
            if abs(angle_diff - 180) <= tolerances['opposition']:
                aspects.append((planet1, planet2, 'Opposition'))
                print(f"DEBUG: {planet1} and {planet2} form an Opposition at {angle_diff:.2f}°")

            # Check for trine (120°) using the provided tolerance
            if abs(angle_diff - 120) <= tolerances['trine']:
                aspects.append((planet1, planet2, 'Trine'))
                print(f"DEBUG: {planet1} and {planet2} form a Trine at {angle_diff:.2f}°")

            # Check for sextile (60°) using the provided tolerance
            if abs(angle_diff - 60) <= tolerances['sextile']:
                aspects.append((planet1, planet2, 'Sextile'))
                print(f"DEBUG: {planet1} and {planet2} form a Sextile at {angle_diff:.2f}°")

    return aspects

# Example usage
if __name__ == "__main__":
    # Example planetary positions (in degrees)
    chart_data = {
        'Sun': {"degrees": 0.0},
        'Moon': {"degrees": 0.03},
        'Mercury': {"degrees": -2.08},
        'Venus': {"degrees": -1.41},
        'Mars': {"degrees": 2.00},
        'Jupiter': {"degrees": 0.99},
        'Saturn': {"degrees": 0.93},
        'Uranus': {"degrees": 0.71},
        'Neptune': {"degrees": 1.78},
        'Pluto': {"degrees": 12.26}
    }

    print("\n=== Birth Chart ===")
    for planet, data in chart_data.items():
        print(f"{planet}: {data['degrees']:.2f}°")

    # Define the tolerances for different aspects
    tolerances = {
        'conjunction': 6,  # Conjunction tolerance (0°)
        'square': 8,       # Square tolerance (90°)
        'opposition': 9,   # Opposition tolerance (180°)
        'trine': 7,        # Trine tolerance (120°)
        'sextile': 5       # Sextile tolerance (60°)
    }

    # Run aspect calculation with provided tolerances
    aspects = calculate_aspects(chart_data, tolerances)

    print("\nAspects:")
    for aspect in aspects:
        print(f"{aspect[0]} and {aspect[1]} form a {aspect[2]}")
