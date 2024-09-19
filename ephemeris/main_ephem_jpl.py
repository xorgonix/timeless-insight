import json
from tabulate import tabulate
from astro_utils_jpl import create_observer_jpl, get_planetary_positions_jpl, calculate_aspects

# Function to generate the chart and store it in a JSON file
def generate_chart(birth_date_time, latitude, longitude):
    # Create observer
    observer_time, observer_location = create_observer_jpl(birth_date_time, latitude, longitude)
    
    # Get planetary positions
    planetary_positions = get_planetary_positions_jpl(observer_time, observer_location)

    # Calculate planetary aspects
    aspects = calculate_aspects(planetary_positions)

    # Store chart data in dictionary
    chart_data = {
        "birth_details": {
            "location": {
                "latitude": latitude,
                "longitude": longitude
            }
        },
        "planets": planetary_positions,
        "aspects": aspects
    }

    # Save chart data to JSON
    with open("birth_chart_jpl.json", "w") as json_file:
        json.dump(chart_data, json_file, indent=4)

    return chart_data



# Function to print the chart in a table format
def print_chart(chart_data):
    print("\n=== Birth Chart ===\n")

    # Print planetary positions
    print("Planetary Positions:")
    planet_table = [(planet, data['sign'], f"{data['degrees']}°") 
                    for planet, data in chart_data["planets"].items()]
    print(tabulate(planet_table, headers=["Planet", "Zodiac Sign", "Degrees"], tablefmt="grid"))

    # Print aspects
    print("\nAspects:")
    aspect_table = chart_data["aspects"]
    if aspect_table:
        print(tabulate(aspect_table, headers=["Planet 1", "Planet 2", "Aspect"], tablefmt="grid"))
    else:
        print("No significant aspects found.")

# Example usage
birth_date_time = "1959/02/11 17:30:00"
latitude = 56.3600
longitude = 8.6164

# Generate chart and print
chart_data = generate_chart(birth_date_time, latitude, longitude)
print_chart(chart_data)
