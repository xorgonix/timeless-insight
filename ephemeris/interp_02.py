from InquirerPy import inquirer
import os
import json

def get_json_files(directory):
    """Get a list of JSON files in the specified directory."""
    return [f for f in os.listdir(directory) if f.endswith(".json")]

def read_natal_chart(json_file):
    """Read the natal chart from the selected JSON file."""
    with open(json_file, "r") as file:
        return json.load(file)

def interpret_chart(chart_data, house_system):
    """Interpret the natal chart."""
    print("\n=== Birth Chart Interpretations ===\n")

    # Interpret planetary positions
    print("Planetary Positions:")
    for planet, data in chart_data["planets"].items():
        print(f"{planet} in {data['sign']} at {data['degrees']}°")
    
    # Interpret aspects
    print("\nAspects:")
    for aspect in chart_data["aspects"]:
        print(f"{aspect[0]} and {aspect[1]}: {aspect[2]}")
    
    # Print house system info
    print(f"\nHouse System: {house_system}")
    if house_system == "whole_sign":
        print("Whole Sign Houses:", ", ".join(chart_data["houses"]["whole_sign"]))
    else:
        print("Placidus House Cusps:", ", ".join(f"{cusp}°" for cusp in chart_data["houses"]["placidus"]))

if __name__ == "__main__":
    # Get list of JSON files in the current directory
    json_files = get_json_files(".")

    # Prompt user to select a JSON file
    json_file = inquirer.filepath(
        message="Select the birth chart JSON file:",
        validate=lambda path: path in json_files,
        only_files=True,
        default=json_files[0] if json_files else None,
    ).execute()

    # Prompt user to select a house system
    house_system = inquirer.select(
        message="Which house system would you like to use?",
        choices=["whole_sign", "placidus"],
    ).execute()

    # Read the selected JSON file
    natal_chart = read_natal_chart(json_file)

    # Interpret the natal chart with the chosen house system
    interpret_chart(natal_chart, house_system)
