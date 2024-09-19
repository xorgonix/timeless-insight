import ephem
import math
from tabulate import tabulate

# Define a class to handle the observer (birth details)
class Observer:
    def __init__(self, birth_date_time, latitude, longitude):
        self.observer = ephem.Observer()
        self.observer.date = birth_date_time
        self.observer.lat = str(latitude)
        self.observer.lon = str(longitude)

# Class for calculating planetary positions and zodiac signs
class PlanetaryPositions:
    def __init__(self, observer):
        self.observer = observer

    def get_planetary_positions(self):
        planets = ['Sun', 'Moon', 'Mercury', 'Venus', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune', 'Pluto']
        positions = {}
        for planet_name in planets:
            body = getattr(ephem, planet_name)()
            body.compute(self.observer.observer)
            ecliptic_lon = ephem.Ecliptic(body).lon
            positions[planet_name] = ecliptic_lon  # Ecliptic longitude in radians
        return positions

    def ecliptic_to_zodiac(self, ecliptic_longitude):
        degrees = math.degrees(ecliptic_longitude)  # Convert from radians to degrees
        zodiac_signs = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 
                        'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
        sign = zodiac_signs[int(degrees // 30)]
        degrees_within_sign = degrees % 30
        return sign, degrees_within_sign

# Class to calculate houses and rising sign (Ascendant)
class AstrologicalHouses:
    def __init__(self, observer):
        self.observer = observer

    def calculate_ascendant(self):
        # Get the local sidereal time in radians
        sidereal_time = self.observer.observer.sidereal_time()

        # Longitude of the Ascendant is the sidereal time minus the observer's longitude
        ascendant_longitude = (sidereal_time - self.observer.observer.lon) % (2 * math.pi)  # Keep within 0-2π range

        # Convert to degrees and find the zodiac sign
        ascendant_degrees = math.degrees(ascendant_longitude)
        zodiac_signs = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 
                        'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
        sign = zodiac_signs[int(ascendant_degrees // 30)]
        degrees_within_sign = ascendant_degrees % 30

        return sign, degrees_within_sign

    def calculate_mc(self):
        """Calculates the Midheaven (MC) or 10th house cusp."""
        observer = self.observer.observer
        # The Midheaven is calculated based on the observer's local meridian
        mc_longitude = observer.sidereal_time() + (math.pi / 2)
        mc_longitude = mc_longitude % (2 * math.pi)  # Keep within the 0-2π range
        mc_degrees = math.degrees(mc_longitude)
        return mc_degrees

    def calculate_placidus_houses(self):
        """Simplified Placidus House Calculation: uses ascendant and MC for approximation."""
        # Ascendant (1st house cusp)
        ascendant_degrees = self.calculate_ascendant()[1]
        
        # Midheaven (MC or 10th house cusp)
        mc_degrees = self.calculate_mc()

        # Approximate other house cusps by splitting the quadrants (between Ascendant and MC)
        house_cusps = [ascendant_degrees]
        
        # Approximate intermediate house cusps (this is simplified, not fully accurate)
        for i in range(1, 7):  # For houses 2 through 6
            house_cusps.append((ascendant_degrees + i * (mc_degrees - ascendant_degrees) / 6) % 360)

        # Now approximate the opposite houses (7th through 12th) by adding 180 degrees to the first set
        for cusp in house_cusps[:6]:
            house_cusps.append((cusp + 180) % 360)

        return house_cusps

    def calculate_whole_sign_houses(self, ascendant_sign):
        zodiac_signs = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 
                        'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
        first_house_index = zodiac_signs.index(ascendant_sign)
        # Rotate zodiac signs so the first house starts with the Ascendant sign
        houses = zodiac_signs[first_house_index:] + zodiac_signs[:first_house_index]
        return houses

# Class for calculating planetary aspects
class Aspects:
    def __init__(self, planetary_positions):
        self.planetary_positions = planetary_positions

    def calculate_aspects(self):
        aspects = []
        planet_names = list(self.planetary_positions.keys())
        for i in range(len(planet_names)):
            for j in range(i + 1, len(planet_names)):
                planet1 = planet_names[i]
                planet2 = planet_names[j]
                angle_diff = abs(self.planetary_positions[planet1] - self.planetary_positions[planet2])
                angle_diff_deg = math.degrees(angle_diff)
                
                if angle_diff_deg > 180:
                    angle_diff_deg = 360 - angle_diff_deg
                
                if abs(angle_diff_deg - 0) <= 6:
                    aspects.append((planet1, planet2, 'Conjunction'))
                elif abs(angle_diff_deg - 90) <= 6:
                    aspects.append((planet1, planet2, 'Square'))
                elif abs(angle_diff_deg - 180) <= 6:
                    aspects.append((planet1, planet2, 'Opposition'))
        return aspects

# Main class that ties everything together
class BirthChart:
    def __init__(self, birth_date_time, latitude, longitude):
        self.observer = Observer(birth_date_time, latitude, longitude)
        self.planetary_positions = PlanetaryPositions(self.observer)
        self.houses = AstrologicalHouses(self.observer)
        self.aspects = None

    def generate_chart(self):
        # Step 1: Calculate planetary positions
        positions = self.planetary_positions.get_planetary_positions()
        zodiac_positions = {planet: self.planetary_positions.ecliptic_to_zodiac(pos) for planet, pos in positions.items()}

        # Step 2: Calculate ascendant (rising sign)
        ascendant_sign, ascendant_degrees = self.houses.calculate_ascendant()

        # Step 3: Calculate both house systems
        whole_sign_houses = self.houses.calculate_whole_sign_houses(ascendant_sign)
        placidus_houses = self.houses.calculate_placidus_houses()

        # Step 4: Calculate aspects
        self.aspects = Aspects(positions)
        aspects = self.aspects.calculate_aspects()

        return zodiac_positions, ascendant_sign, ascendant_degrees, whole_sign_houses, placidus_houses, aspects

    def print_chart(self, zodiac_positions, ascendant_sign, ascendant_degrees, whole_sign_houses, placidus_houses, aspects):
        # Print the Zodiac positions table
        positions_table = [(planet, sign, f"{degrees:.2f}°") for planet, (sign, degrees) in zodiac_positions.items()]
        print("Planetary Positions:")
        print(tabulate(positions_table, headers=["Planet", "Zodiac Sign", "Degrees"], tablefmt="grid"))

        # Print the Ascendant
        print(f"\nAscendant (Rising Sign): {ascendant_sign} at {ascendant_degrees:.2f}°")

        # Print Whole Sign Houses
        print("\nWhole Sign Houses:")
        for i, house in enumerate(whole_sign_houses):
            print(f"House {i+1}: {house}")

        # Print Placidus Houses
        print("\nPlacidus Houses (Cusps):", placidus_houses)

        # Print Aspects
        if aspects:
            aspects_table = [(planet1, planet2, aspect) for planet1, planet2, aspect in aspects]
            print("\nAspects:")
            print(tabulate(aspects_table, headers=["Planet 1", "Planet 2", "Aspect"], tablefmt="grid"))
        else:
            print("\nNo significant aspects found.")


# Example usage
birth_date_time = "1959/02/11 17:30:00"
latitude = 56.3600
longitude = 8.6164

birth_chart = BirthChart(birth_date_time, latitude, longitude)
zodiac_positions, ascendant_sign, ascendant_degrees, whole_sign_houses, placidus_houses, aspects = birth_chart.generate_chart()
birth_chart.print_chart(zodiac_positions, ascendant_sign, ascendant_degrees, whole_sign_houses, placidus_houses, aspects)
