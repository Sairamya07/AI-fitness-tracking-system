import os
from groq import Groq
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Get API key
api_key = os.getenv("GROQ_API_KEY")

# Check if API key exists
if not api_key:
    raise ValueError("Groq API key is not configured. Please set GROQ_API_KEY in the .env file.")

# Initialize client
client = Groq(api_key=api_key)

import json

def get_fitness_analysis(age, weight, steps, calories, workout, water, goal, fitness_level):

    prompt = f"""
You are an expert AI Fitness Trainer and Nutritionist.

Analyze the following user fitness data:
Age: {age}
Weight: {weight} kg
Steps Walked: {steps}
Calories Consumed: {calories}
Workout Duration: {workout} minutes
Water Intake: {water} liters
Fitness Goal: {goal}
Fitness Level: {fitness_level}

You MUST return the output ONLY as a valid JSON object. 
IMPORTANT: DO NOT include markdown code blocks. DO NOT wrap the output in ```json ... ```. 
Return ONLY a raw JSON object starting with {{ and ending with }}.

The JSON must contain exactly these 4 keys, and the value for EACH key MUST be a plain, formatted string:

1. "summary": A quick overview string of the user’s current fitness profile and goals. This MUST be formatted as a clear bulleted list, where each bullet point starts on a new line with a symbol (e.g. "• ") for easy readability. Do not output it as a single paragraph.
2. "workout": A personalized workout plan string based on their {goal} and {fitness_level}.
3. "diet": A dietary guidance and tips string to complement the workout plan.
4. "raw": A combined detailed message string containing a full greeting, workout breakdown, exercise instructions, safety tips, diet recommendations, and motivation.

Keep the string text for each value formatted nicely with line breaks (using \\n) where appropriate.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        content = response.choices[0].message.content
        
        # Strip potential markdown formatting if the model disobeys instructions
        content = content.strip()
        if content.startswith("```json"):
            content = content[7:]
        elif content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
        content = content.strip()
        
        # strict=False allows unescaped control characters (like raw literal newlines) inside strings
        parsed_data = json.loads(content, strict=False)
        
        # Ensure all required keys exist and are converted to strings if the LLM disobeyed
        def ensure_string(val, default):
            if val is None:
                return default
            if isinstance(val, (dict, list)):
                # If the LLM returned a nested object, convert it to a formatted JSON string
                # or extract the text if it's a common pattern like {"text": "..."}
                if isinstance(val, dict) and 'text' in val:
                   return str(val['text'])
                return json.dumps(val, indent=2)
            return str(val)

        return {
            "summary": ensure_string(parsed_data.get("summary"), "Summary not generated."),
            "workout": ensure_string(parsed_data.get("workout"), "Workout plan not generated."),
            "diet": ensure_string(parsed_data.get("diet"), "Dietary tips not generated."),
            "raw": ensure_string(parsed_data.get("raw"), content)
        }
    except Exception as e:
        return {
            "error": f"Failed to generate analysis: {str(e)}",
            "summary": "Error",
            "workout": "Error",
            "diet": "Error",
            "raw": "Error"
        }