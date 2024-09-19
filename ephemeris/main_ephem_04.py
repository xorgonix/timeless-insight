import json
from tabulate import tabulate
from astro_utils import create_observer, get_planetary_positions, calculate_ascendant, calculate_whole_sign_houses, calculate_placidus_houses, calculate_aspects

def generate_chart(birth_date_time, latitude, longitude):
    observer = create_observer(birth_date_time, latitude, longitude)
    
    # Get planetary positions
    planetary_positions = get_planetary_positions(observer)

    # Get ascendant and house information
    ascendant_sign, ascendant_degrees = calculate_ascendant(observer)
    whole_sign_houses = calculate_whole_sign_houses(ascendant_sign)
    placidus_houses = calculate_placidus_houses(observer)

    # Calculate aspects between planets
    aspects = calculate_aspects(planetary_positions)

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
        "planets": planetary_positions,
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

def print_chart(chart_data):
    print("\nAscendant (Rising Sign):", chart_data['birth_details']['ascendant'])
    print("\nPlanetary Positions:")
    print(tabulate([(planet, data['sign'], f"{data['degrees']}°", data.get('retrograde', False)) 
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

chart_data = generate_chart(birth_date_time, latitude, longitude)
print_chart(chart_data)
