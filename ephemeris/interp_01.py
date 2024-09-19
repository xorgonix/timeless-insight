import json
from planet_interpretations import planet_interpretations  # Import from the separate file



# Interpretations for aspects
aspect_interpretations = {
    "Conjunction": "A conjunction represents a powerful blending of energies between two planets, often intensifying the qualities of the planets involved.",
    "Square": "A square represents tension or conflict between two planetary energies. This aspect requires effort and compromise to overcome obstacles.",
    "Opposition": "An opposition indicates a push-pull dynamic or balance needed between two planets, often highlighting areas of conflict or external challenges.",
    "Trine": "A trine suggests a harmonious flow of energy between planets. This aspect brings ease, talents, and natural abilities in the areas involved.",
    "Sextile": "A sextile represents opportunities and cooperation between planetary energies. It indicates potential for growth through effort and initiative.",
    "Quincunx": "A quincunx represents an awkward or misaligned connection between planets. This aspect often requires adjustment or sacrifice to find balance.",
    "Semisquare": "A semisquare suggests mild tension or discomfort between planetary energies, often causing small obstacles or frustrations.",
    "Sesquiquadrate": "A sesquiquadrate represents a challenging aspect similar to a square but with less intensity, often causing internal struggles.",
    "Quintile": "A quintile suggests creative, unique, and sometimes unpredictable energy between the planets. It often highlights talents and innovative ideas.",
    "Biquintile": "A biquintile indicates creative flow and potential for unique solutions, especially in areas related to self-expression and personal goals."
}

specific_aspect_interpretations = {
    # Sun Aspects
    ("Sun", "Mercury", "Conjunction"): "This conjunction enhances mental clarity, communication, and self-expression. It represents a blending of ego and intellect.",
    ("Sun", "Venus", "Conjunction"): "This conjunction increases charm and sociability. It brings balance between love and self-expression, often boosting creativity.",
    ("Sun", "Mars", "Square"): "This square can bring tension between self-expression and aggression. Impulsiveness or frustration can occur if energy isn't directed well.",
    ("Sun", "Jupiter", "Trine"): "This trine brings optimism and an expansive outlook on life. Opportunities for growth and success come easily under this influence.",
    ("Sun", "Saturn", "Square"): "This square can bring feelings of restriction or challenge to self-expression and authority. It may require hard work and discipline to overcome.",
    ("Sun", "Uranus", "Opposition"): "This opposition brings a clash between individual freedom and authority. It can cause rebelliousness or sudden changes in self-expression.",
    ("Sun", "Neptune", "Sextile"): "This sextile enhances imagination and spiritual awareness. It's a good time for artistic endeavors and connecting with deeper purposes.",
    ("Sun", "Pluto", "Opposition"): "An opposition between the Sun and Pluto suggests intense power struggles or transformation that challenges one's personal identity and authority.",

    # Moon Aspects
    ("Moon", "Mercury", "Sextile"): "This sextile makes it easier to communicate feelings. It's a good time for emotional discussions or understanding others' feelings.",
    ("Moon", "Venus", "Trine"): "A harmonious trine between the Moon and Venus brings emotional satisfaction, love, and nurturing in relationships. It's ideal for domestic matters.",
    ("Moon", "Mars", "Square"): "This square can bring emotional volatility or conflicts. It may manifest as irritability or impulsiveness in personal matters.",
    ("Moon", "Jupiter", "Trine"): "This trine enhances optimism and emotional well-being. It's a good time for expanding your emotional horizons through learning or travel.",
    ("Moon", "Saturn", "Conjunction"): "This conjunction creates emotional restraint and a serious approach to relationships. It offers emotional maturity but can feel heavy.",
    ("Moon", "Uranus", "Opposition"): "An opposition between the Moon and Uranus brings emotional instability and sudden changes, possibly disrupting family or personal life.",
    ("Moon", "Neptune", "Square"): "This square can cause confusion or deception in emotional matters. It's important to stay grounded and avoid idealizing situations.",
    ("Moon", "Pluto", "Sextile"): "This sextile supports emotional transformation and deep connections. It’s a time for healing deep-seated emotional wounds.",

    # Mercury Aspects
    ("Mercury", "Venus", "Conjunction"): "This conjunction enhances charm and diplomacy in communication. It's ideal for artistic expression, writing, and socializing.",
    ("Mercury", "Mars", "Square"): "This square may lead to hasty communication or arguments. There's a tendency toward impatience and miscommunication, so caution is advised.",
    ("Mercury", "Jupiter", "Trine"): "This trine expands your thinking and enhances communication. It's a great time for learning, teaching, or traveling to broaden your horizons.",
    ("Mercury", "Saturn", "Sextile"): "This sextile encourages disciplined thinking and focus. It's a good time for working on long-term projects requiring concentration.",
    ("Mercury", "Uranus", "Conjunction"): "This conjunction brings sudden insights and unconventional ideas. It's a time for thinking outside the box and embracing innovation.",
    ("Mercury", "Neptune", "Square"): "This square may cause confusion in communication. Be wary of misunderstandings or idealizing situations without clarity.",
    ("Mercury", "Pluto", "Trine"): "This trine brings depth and intensity to communication. It’s a time for profound conversations or research into deeper truths.",

    # Venus Aspects
    ("Venus", "Mars", "Conjunction"): "This conjunction creates a strong drive for love and passion. There's an increase in physical attraction, but it can also lead to impulsiveness in relationships.",
    ("Venus", "Jupiter", "Trine"): "This trine enhances love, joy, and harmony. It's a great time for relationships, creativity, and social activities, bringing abundance and good fortune.",
    ("Venus", "Saturn", "Square"): "This square can bring restrictions or challenges in relationships, often requiring patience and commitment. It’s a time for working through difficulties.",
    ("Venus", "Uranus", "Opposition"): "This opposition may bring sudden changes or disruptions in relationships. There is a need for balance between freedom and commitment.",
    ("Venus", "Neptune", "Trine"): "This trine fosters compassion and idealism in relationships. It’s an excellent time for artistic pursuits and romantic connections.",
    ("Venus", "Pluto", "Sextile"): "This sextile intensifies love and desire, deepening emotional bonds. It's a powerful time for transformation through relationships.",

    # Mars Aspects
    ("Mars", "Jupiter", "Opposition"): "An opposition between Mars and Jupiter may lead to overconfidence or impulsive action. There's a need for balance between enthusiasm and moderation.",
    ("Mars", "Saturn", "Sextile"): "This sextile helps focus Mars’ energy constructively. It provides the discipline and drive to work toward long-term goals with determination.",
    ("Mars", "Uranus", "Square"): "This square can bring sudden disruptions or accidents due to impulsive actions. It's a time to be cautious and avoid rash decisions.",
    ("Mars", "Neptune", "Trine"): "This trine channels Mars' energy into spiritual or creative pursuits. It's a time for taking inspired action toward your dreams.",
    ("Mars", "Pluto", "Square"): "This square can bring power struggles or intense confrontations. It’s a time for transforming personal will and drive through challenges.",

    # Jupiter Aspects
    ("Jupiter", "Saturn", "Conjunction"): "This conjunction brings opportunities for growth through disciplined, responsible actions. It’s a time to consolidate efforts and work toward long-term success.",
    ("Jupiter", "Uranus", "Trine"): "This trine enhances creativity and brings unexpected opportunities for growth and expansion. It’s a time for innovation and forward-thinking.",
    ("Jupiter", "Neptune", "Square"): "This square can bring over-idealism or escapism. There's a tendency toward unrealistic expectations, especially in spiritual or philosophical matters.",
    ("Jupiter", "Pluto", "Sextile"): "This sextile brings powerful opportunities for transformation and success. It's a good time to pursue big ambitions with optimism and drive.",

    # Saturn Aspects
    ("Saturn", "Uranus", "Opposition"): "An opposition between Saturn and Uranus creates tension between the need for structure and the desire for freedom. It often brings sudden changes that challenge established routines.",
    ("Saturn", "Neptune", "Sextile"): "This sextile allows for the integration of dreams and discipline. It's a time to make practical progress toward spiritual or creative goals.",
    ("Saturn", "Pluto", "Trine"): "This trine allows for deep, transformative work with stability and discipline. It’s a powerful time for working toward long-term, meaningful changes.",
    
    # Uranus Aspects
    ("Uranus", "Neptune", "Sextile"): "This sextile promotes visionary and progressive ideas. It’s a good time for spiritual awakening and unconventional thinking.",
    ("Uranus", "Pluto", "Conjunction"): "A conjunction between Uranus and Pluto signals profound social or personal transformation. It often brings revolutionary changes and upheavals.",

    # Neptune Aspects
    ("Neptune", "Pluto", "Sextile"): "This sextile enhances spiritual growth and intuitive transformation. It’s a time for deep reflection and connecting with the unseen realms.",
    ("Neptune", "Venus", "Square"): "This square can bring confusion or deception in love and finances. Be cautious of overly idealistic expectations in relationships."
}



# Function to interpret planets in signs
def interpret_planet_sign(planet, sign):
    if planet in planet_interpretations and sign in planet_interpretations[planet]:
        return planet_interpretations[planet][sign]
    else:
        return f"Interpretation for {planet} in {sign} is not available yet."

# Function to interpret aspects between planets
def interpret_aspects(aspects):
    interpretations = []
    for aspect in aspects:
        planet1, planet2, aspect_type = aspect

        # Check for specific interpretations
        specific_key = (planet1, planet2, aspect_type)
        specific_interpretation = specific_aspect_interpretations.get(specific_key)

        if not specific_interpretation:
            # Try reversed planet order if the specific interpretation is missing
            specific_key_reversed = (planet2, planet1, aspect_type)
            specific_interpretation = specific_aspect_interpretations.get(specific_key_reversed)

        if specific_interpretation:
            interpretations.append(f"{planet1} and {planet2}: {aspect_type}: {specific_interpretation}")
        else:
            # Fall back to general aspect interpretation
            general_interpretation = aspect_interpretations.get(aspect_type, "Unknown aspect")
            interpretations.append(f"{planet1} and {planet2}: {aspect_type}: {general_interpretation}")

    return interpretations

# Main function to read the JSON file and provide interpretations
def interpret_chart(json_file):
    with open(json_file, "r") as file:
        chart_data = json.load(file)

    print("\n=== Birth Chart Interpretations ===\n")

    # Interpret planetary positions
    print("Planetary Positions:")
    for planet, data in chart_data["planets"].items():
        interpretation = interpret_planet_sign(planet, data["sign"])
        print(f"{planet} in {data['sign']}: {interpretation}")

    # Interpret aspects
    print("\nAspects:")
    aspect_interpretations = interpret_aspects(chart_data["aspects"])
    for interpretation in aspect_interpretations:
        print(interpretation)

    # Print house system info
    print("\nHouse Systems:")
    print("Whole Sign Houses:", ", ".join(chart_data["houses"]["whole_sign"]))
    print("Placidus House Cusps:", ", ".join(f"{cusp}°" for cusp in chart_data["houses"]["placidus"]))

# Example usage
if __name__ == "__main__":
    # You can modify this to accept a file path from the user or a command line argument
    json_file = input("Enter the path to the birth chart JSON file: ")
    interpret_chart(json_file)
