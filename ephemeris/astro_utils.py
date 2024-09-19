import ephem
import math

# Function to create an observer
def create_observer(birth_date_time, latitude, longitude):
    observer = ephem.Observer()
    observer.date = birth_date_time
    observer.lat = str(latitude)
    observer.lon = str(longitude)
    return observer

# Function to calculate planetary positions
def get_planetary_positions(observer):
    planets = ['Sun', 'Moon', 'Mercury', 'Venus', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune', 'Pluto']
    positions = {}
    for planet_name in planets:
        body = getattr(ephem, planet_name)()
        body.compute(observer)

        # Calculate retrograde status by comparing today's and yesterday's position
        observer.date = ephem.Date(observer.date - 1)  # Move back one day
        body.compute(observer)
        previous_ecliptic_lon = ephem.Ecliptic(body).lon

        observer.date = ephem.Date(observer.date + 1)  # Return to original date
        body.compute(observer)
        current_ecliptic_lon = ephem.Ecliptic(body).lon

        retrograde = current_ecliptic_lon < previous_ecliptic_lon

        positions[planet_name] = {
            "sign": ecliptic_to_zodiac(current_ecliptic_lon)[0],
            "degrees": round(math.degrees(current_ecliptic_lon), 2),
            "retrograde": retrograde
        }
    return positions

# Function to convert ecliptic longitude to zodiac sign
def ecliptic_to_zodiac(ecliptic_longitude):
    degrees = math.degrees(ecliptic_longitude)  # Convert from radians to degrees
    zodiac_signs = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 
                    'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
    sign = zodiac_signs[int(degrees // 30)]
    degrees_within_sign = degrees % 30
    return sign, degrees_within_sign

# Function to calculate the Ascendant (Rising Sign)
def calculate_ascendant(observer):
    sidereal_time = observer.sidereal_time()

    # Longitude of the Ascendant is the sidereal time minus the observer's longitude
    ascendant_longitude = (sidereal_time - observer.lon) % (2 * math.pi)  # Keep within 0-2π range
    ascendant_degrees = math.degrees(ascendant_longitude)
    sign = ecliptic_to_zodiac(ascendant_longitude)[0]
    degrees_within_sign = ascendant_degrees % 30

    return sign, round(degrees_within_sign, 2)

# Function to calculate the Midheaven (MC) or 10th house cusp
def calculate_mc(observer):
    mc_longitude = observer.sidereal_time() + (math.pi / 2)
    mc_longitude = mc_longitude % (2 * math.pi)
    mc_degrees = math.degrees(mc_longitude)
    return round(mc_degrees, 2)

# Function to calculate Placidus houses
def calculate_placidus_houses(observer):
    ascendant_degrees = calculate_ascendant(observer)[1]
    mc_degrees = calculate_mc(observer)

    house_cusps = [ascendant_degrees]
    
    for i in range(1, 7):  # For houses 2 through 6
        cusp = (ascendant_degrees + i * (mc_degrees - ascendant_degrees) / 6) % 360
        house_cusps.append(round(cusp, 2))

    for cusp in house_cusps[:6]:
        house_cusps.append(round((cusp + 180) % 360, 2))

    return house_cusps

# Function to calculate Whole Sign houses
def calculate_whole_sign_houses(ascendant_sign):
    zodiac_signs = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 
                    'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
    first_house_index = zodiac_signs.index(ascendant_sign)
    houses = zodiac_signs[first_house_index:] + zodiac_signs[:first_house_index]
    return houses

# Function to calculate planetary aspects
def calculate_aspects(planetary_positions):
    aspects = []
    planet_names = list(planetary_positions.keys())
    for i in range(len(planet_names)):
        for j in range(i + 1, len(planet_names)):
            planet1 = planet_names[i]
            planet2 = planet_names[j]
            angle_diff = abs(planetary_positions[planet1]["degrees"] - planetary_positions[planet2]["degrees"])
            if angle_diff > 180:
                angle_diff = 360 - angle_diff
            
            if abs(angle_diff - 0) <= 6:
                aspects.append((planet1, planet2, 'Conjunction'))
            elif abs(angle_diff - 90) <= 6:
                aspects.append((planet1, planet2, 'Square'))
            elif abs(angle_diff - 180) <= 6:
                aspects.append((planet1, planet2, 'Opposition'))
    return aspects


# Function to calculate aspects between natal and transiting planets
def calculate_transiting_aspects(natal_positions, transiting_positions):
    """
    Calculate aspects between natal and transiting planets.
    """
    aspects = []
    natal_planet_names = list(natal_positions.keys())
    transiting_planet_names = list(transiting_positions.keys())
    
    # Compare each natal planet with each transiting planet
    for natal_planet in natal_planet_names:
        natal_degrees = natal_positions[natal_planet]["degrees"]
        for transiting_planet in transiting_planet_names:
            transiting_degrees = transiting_positions[transiting_planet]["degrees"]
            
            # Calculate the angular difference between the planets
            angle_diff = abs(natal_degrees - transiting_degrees)
            if angle_diff > 180:
                angle_diff = 360 - angle_diff
            
            # Check for aspects (Conjunction, Square, Opposition, etc.)
            if abs(angle_diff - 0) <= 6:
                aspects.append((natal_planet, transiting_planet, 'Conjunction'))
            elif abs(angle_diff - 90) <= 6:
                aspects.append((natal_planet, transiting_planet, 'Square'))
            elif abs(angle_diff - 180) <= 6:
                aspects.append((natal_planet, transiting_planet, 'Opposition'))
            elif abs(angle_diff - 120) <= 6:
                aspects.append((natal_planet, transiting_planet, 'Trine'))
            elif abs(angle_diff - 60) <= 6:
                aspects.append((natal_planet, transiting_planet, 'Sextile'))
                
    return aspects




# Function to get planetary positions for the current date
def get_transiting_planetary_positions(current_date):
    observer = ephem.Observer()
    observer.date = current_date  # Set the date to the current day
    return get_planetary_positions(observer)  # Reuse existing function
