import ephem
import math
import json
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

            # Calculate retrograde status by comparing today's and yesterday's position
            self.observer.observer.date = ephem.Date(self.observer.observer.date - 1)  # Move back one day
            body.compute(self.observer.observer)
            previous_ecliptic_lon = ephem.Ecliptic(body).lon

            self.observer.observer.date = ephem.Date(self.observer.observer.date + 1)  # Return to original date
            body.compute(self.observer.observer)
            current_ecliptic_lon = ephem.Ecliptic(body).lon

            retrograde = current_ecliptic_lon < previous_ecliptic_lon

            positions[planet_name] = {
                "sign": self.ecliptic_to_zodiac(current_ecliptic_lon)[0],
                "degrees": round(math.degrees(current_ecliptic_lon), 2),
                "retrograde": retrograde
            }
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

        return sign, round(degrees_within_sign, 2)

    def calculate_mc(self):
        """Calculates the Midheaven (MC) or 10th house cusp."""
        observer = self.observer.observer
        mc_longitude = observer.sidereal_time() + (math.pi / 2)
        mc_longitude = mc_longitude % (2 * math.pi)  # Keep within the 0-2π range
        mc_degrees = math.degrees(mc_longitude)
        return round(mc_degrees, 2)

    def calculate_placidus_houses(self):
        """Simplified Placidus House Calculation: uses ascendant and MC for approximation."""
        ascendant_degrees = self.calculate_ascendant()[1]
        mc_degrees = self.calculate_mc()

        house_cusps = [ascendant_degrees]
        
        for i in range(1, 7):  # For houses 2 through 6
            house_cusps.append(round((ascendant_degrees + i * (mc_degrees - ascendant_degrees) / 6) % 360, 2))

        for cusp in house_cusps[:6]:
            house_cusps.append(round((cusp + 180) % 360, 2))

        return house_cusps

    def calculate_whole_sign_houses(self, ascendant_sign):
        zodiac_signs = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 
                        'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
        first_house_index = zodiac_signs.index(ascendant_sign)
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
                angle_diff = abs(self.planetary_positions[planet1]["degrees"] - self.planetary_positions[planet2]["degrees"])
                if angle_diff > 180:
                    angle_diff = 360 - angle_diff
                
                if abs(angle_diff - 0) <= 6:
                    aspects.append((planet1, planet2, 'Conjunction'))
                elif abs(angle_diff - 90) <= 6:
                    aspects.append((planet1, planet2, 'Square'))
                elif abs(angle_diff - 180) <= 6:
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
        positions = self.planetary_positions.get_planetary_positions()
        ascendant_sign, ascendant_degrees = self.houses.calculate_ascendant()
        whole_sign_houses = self.houses.calculate_whole_sign_houses(ascendant_sign)
        placidus_houses = self.houses.calculate_placidus_houses()
        self.aspects = Aspects(positions)
        aspects = self.aspects.calculate_aspects()

        # Store results in a dictionary
        chart_data = {
            "birth_details": {
                "ascendant": {
                    "sign": ascendant_sign,
                    "degrees": ascendant_degrees
                },
                "location": {
                    "latitude": latitude,
                    "longitude": longitude
                }
            },
            "planets": positions,
            "houses": {
                "whole_sign": whole_sign_houses,
                "placidus": placidus_houses
            },
            "aspects": aspects
        }

        # Save to JSON
        with open("birth_chart.json", "w") as json_file:
            json.dump(chart_data, json_file, indent=4)

        return chart_data

    def print_chart(self, chart_data):
        print("\nAscendant (Rising Sign):", chart_data['birth_details']['ascendant'])
        print("\nPlanetary Positions:")
        print(tabulate([(planet, data['sign'], f"{data['degrees']}°", data['retrograde']) 
                        for planet, data in chart_data['planets'].items()],
                       headers=["Planet", "Zodiac Sign", "Degrees", "Retrograde"], tablefmt="grid"))

        print("\nWhole Sign Houses:")
        for i, house in enumerate(chart_data["houses"]["whole_sign"], 1):
            print(f"House {i}: {house}")

        print("\nPlacidus Houses:")
        for i, cusp in enumerate(chart_data["houses"]["placidus"], 1):
            print(f"House {i}: {cusp}°")

        if chart_data["aspects"]:
            print("\nAspects:")
            print(tabulate(chart_data["aspects"], headers=["Planet 1", "Planet 2", "Aspect"], tablefmt="grid"))
        else:
            print("\nNo significant aspects found.")

# Example usage
birth_date_time = "1959/02/11 17:30:00"
latitude = 56.3600
longitude = 8.6164

birth_chart = BirthChart(birth_date_time, latitude, longitude)
chart_data = birth_chart.generate_chart()
birth_chart.print_chart(chart_data)
