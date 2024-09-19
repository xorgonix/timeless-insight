import json
from datetime import datetime
from astro_utils import get_transiting_planetary_positions, calculate_transiting_aspects

# Function to read the natal chart from JSON
def read_natal_chart(json_file):
    with open(json_file, "r") as file:
        return json.load(file)

# Function to generate daily horoscope based on natal and transiting planets
def generate_daily_horoscope(natal_chart, current_date):
    # Get today's planetary positions (transiting planets)
    transiting_positions = get_transiting_planetary_positions(current_date)

    # Get the natal planetary positions from the natal chart
    natal_positions = natal_chart["planets"]

    # Calculate aspects between natal and transiting planets
    aspects = calculate_transiting_aspects(natal_positions, transiting_positions)

    # Interpret aspects with expanded details
    interpretations = interpret_expanded_aspects(aspects)
    return interpretations

# Expanded aspect interpretations with details for each planet and aspect combination
expanded_aspect_interpretations = {
    ("Sun", "Moon", "Sextile"): "Today is a day of emotional balance and creativity. You’ll find it easy to express yourself, and others will be receptive to your ideas. Focus on nurturing relationships and expressing your emotions.",
    ("Sun", "Jupiter", "Trine"): "An expansive and optimistic energy surrounds you today. Opportunities for growth in your personal and professional life are abundant. It’s a great day to take risks and explore new horizons.",
    ("Sun", "Uranus", "Square"): "Unexpected challenges may disrupt your routine. Stay adaptable, as this aspect brings sudden changes that may require quick thinking and flexibility.",
    ("Moon", "Mars", "Square"): "Emotional tension could lead to irritability today. Be cautious in personal interactions, as conflicts may arise from impulsive reactions.",
    ("Mercury", "Venus", "Trine"): "Communication flows smoothly in relationships today. It’s a great time to express affection and appreciation. Your words carry charm and harmony, making this a good day for romantic or social interactions.",
    ("Mercury", "Jupiter", "Trine"): "Your mind is open to new ideas and philosophies today. It’s an excellent day for learning, teaching, or expanding your intellectual horizons through travel or study.",
    ("Venus", "Sun", "Opposition"): "Tension in relationships may arise today. It’s important to find balance between your needs and those of others. Compromise and understanding will help you navigate any conflicts.",
    ("Mars", "Saturn", "Opposition"): "A push-pull dynamic between action and restraint may frustrate you. This aspect requires patience and perseverance. Avoid rash decisions and focus on long-term goals.",
    ("Jupiter", "Pluto", "Sextile"): "Powerful opportunities for transformation are available today. It’s a good time to pursue big ambitions with confidence and optimism.",
    # Add more expanded interpretations as needed
    
    # Additional entries
    ("Sun", "Neptune", "Sextile"): "Your creativity and intuition are heightened today. This aspect supports artistic endeavors and spiritual exploration. Trust your inner voice.",
    ("Mercury", "Mars", "Square"): "Quick thinking might lead to impulsive actions or heated arguments today. Be mindful of your words and take time to reflect before reacting.",
    ("Venus", "Jupiter", "Square"): "Indulgence in pleasures or overspending is a risk today. While relationships feel warm, be careful not to overcommit or overindulge.",
    ("Saturn", "Uranus", "Opposition"): "A tension between your need for structure and a desire for freedom could create internal conflict. Use this energy to innovate within existing frameworks.",
    ("Mars", "Neptune", "Trine"): "Your drive and ambition are channeled towards creative or spiritual goals. This is an excellent time for taking inspired action towards your dreams.",
    ("Moon", "Jupiter", "Trine"): "Emotional warmth and optimism fill the day. It’s a great time for connecting with loved ones or engaging in activities that expand your emotional horizons.",
    ("Pluto", "Mercury", "Conjunction"): "A deep, transformative conversation or realization could occur today. Your mind is focused on uncovering truths and hidden meanings.",
    ("Jupiter", "Saturn", "Conjunction"): "A rare opportunity to build something meaningful and lasting. Take disciplined, optimistic action towards long-term success.",
    ("Venus", "Pluto", "Sextile"): "Intense emotional or romantic connections are possible today. It’s a time for deepening bonds and embracing transformative love.",
    ("Mars", "Uranus", "Conjunction"): "Expect sudden bursts of energy and a desire for freedom. This aspect brings innovation and a willingness to take bold, decisive action.",
    # Continue adding interpretations as needed    
    
    # Additional entries
    ("Sun", "Saturn", "Square"): "Today may bring challenges in expressing yourself or achieving goals. Patience and hard work are required to overcome obstacles and gain respect.",
    ("Sun", "Pluto", "Trine"): "A powerful day for personal transformation. You have the strength and insight to make significant changes in your life and take control of your destiny.",
    ("Sun", "Mars", "Conjunction"): "You’re filled with energy and drive today. It’s an ideal time for taking bold action, but be careful not to act impulsively or aggressively.",
    ("Sun", "Venus", "Sextile"): "Harmonious interactions and social charm are highlighted today. This is a great time to enjoy love, beauty, and art, as well as strengthen personal relationships.",
    ("Moon", "Saturn", "Conjunction"): "Emotional maturity is key today. You may feel the weight of responsibilities or emotional restraint, but this is a good time for self-reflection and discipline.",
    ("Moon", "Pluto", "Opposition"): "Deep emotional challenges may surface today. You could face power struggles or intense interactions with others that force you to confront unresolved emotions.",
    ("Moon", "Venus", "Trine"): "Emotional harmony and affection flow easily today. It’s a wonderful time to nurture your relationships, express love, and indulge in beauty and comfort.",
    ("Moon", "Mercury", "Sextile"): "Your emotions and mind are in sync today, making communication smoother and more empathetic. It’s an ideal day for expressing feelings or having heartfelt conversations.",
    ("Mercury", "Saturn", "Square"): "Mental strain or communication delays may frustrate you today. Take extra care with details and be patient when dealing with difficult tasks or conversations.",
    ("Mercury", "Uranus", "Trine"): "Innovative ideas flow freely today. It’s a great time for brainstorming or finding creative solutions to problems. Expect flashes of insight and mental breakthroughs.",
    ("Mercury", "Neptune", "Conjunction"): "Your imagination is highly active today, but clarity may be elusive. Use this time for creative pursuits, but avoid making important decisions based on unclear information.",
    ("Venus", "Mars", "Sextile"): "Passion and affection are in balance today. You feel a healthy mix of desire and tenderness in your relationships, making this a great time for romantic or social activities.",
    ("Venus", "Saturn", "Trine"): "Love and responsibility harmonize today. It’s a good time to commit to long-term relationships or build something solid and enduring with loved ones.",
    ("Venus", "Neptune", "Square"): "Romantic idealism may cause confusion or disappointment today. Be wary of seeing only what you want to see in relationships, and try to stay grounded.",
    ("Mars", "Pluto", "Conjunction"): "This aspect brings intense, transformative energy. You have the power to make radical changes, but be cautious of obsessive or destructive tendencies.",
    ("Mars", "Jupiter", "Sextile"): "You feel confident and optimistic, ready to take bold action toward your goals. It’s an excellent time for expanding your horizons and pursuing new opportunities.",
    ("Mars", "Venus", "Trine"): "Passionate energy flows smoothly, creating a perfect balance between assertiveness and charm. It’s a great day for romantic or creative endeavors.",
    ("Jupiter", "Neptune", "Conjunction"): "A time of spiritual and philosophical expansion. You feel drawn to explore higher truths and connect with deeper meaning, but avoid unrealistic expectations.",
    ("Jupiter", "Uranus", "Square"): "Sudden, unexpected opportunities or disruptions may arise. Stay flexible, as this aspect pushes you out of your comfort zone to embrace growth through change.",
    ("Jupiter", "Mercury", "Sextile"): "This aspect supports expansive thinking and optimistic communication. It’s a good day for learning, teaching, or sharing your ideas with others.",
    ("Saturn", "Pluto", "Conjunction"): "A time of deep transformation through hard work and discipline. This aspect demands that you confront challenges head-on to achieve long-lasting change.",
    ("Saturn", "Neptune", "Trine"): "Your dreams and practical efforts align today. You have the focus and discipline to turn your creative visions into reality, step by step.",
    ("Uranus", "Neptune", "Sextile"): "A day for spiritual awakening and innovative ideas. You’re able to integrate new insights and higher truths into your daily life with ease.",
    ("Uranus", "Pluto", "Trine"): "Radical change comes smoothly today. You’re able to transform outdated structures and embrace new ideas, leading to profound personal or societal shifts.",
    ("Pluto", "Neptune", "Sextile"): "Deep spiritual transformation is possible today. This is a time to connect with your inner power and trust in the process of growth and change."

}

# Function to interpret aspects between natal and transiting planets using expanded interpretations
def interpret_expanded_aspects(aspects):
    interpretations = []
    for aspect in aspects:
        planet1, planet2, aspect_type = aspect
        # Check if we have a specific interpretation for this aspect
        key = (planet1, planet2, aspect_type)
        expanded_interpretation = expanded_aspect_interpretations.get(key)

        if expanded_interpretation:
            interpretations.append(f"- Transiting {planet2} forms a {aspect_type} with your natal {planet1}. {expanded_interpretation}")
        else:
            # Fallback to a general interpretation if no specific one is found
            general_interpretation = f"A {aspect_type} between {planet1} and {planet2} brings general influences of this aspect."
            interpretations.append(f"- Transiting {planet2} forms a {aspect_type} with your natal {planet1}. {general_interpretation}")
    return interpretations

if __name__ == "__main__":
    # Example: Path to natal chart JSON file
    json_file = input("Enter the path to the birth chart JSON file: ")

    # Read the natal chart
    natal_chart = read_natal_chart(json_file)

    # Get today's date
    current_date = datetime.now().strftime("%Y/%m/%d")

    # Generate daily horoscope
    horoscope = generate_daily_horoscope(natal_chart, current_date)

    # Output the horoscope with detailed interpretations
    print("\n=== Daily Horoscope ===\n")
    print("Today brings positive opportunities with some manageable challenges. It's a great day to focus on growth and taking advantage of supportive energies.\n")
    print("Key Aspects for Today:\n")
    for interpretation in horoscope:
        print(interpretation)
    
    print("\nClosing Remarks:\n")
    print("With many harmonious influences today, it's a great time to move forward with your plans, focus on personal growth, and enjoy the natural flow of things.")
