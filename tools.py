def get_weather(city):
    return f"{city} today is sunny, 25°C"

def calculate(expression):
    try:
        return str(eval(expression))
    except:
        return "calculation error"

TOOLS = {
    "get_weather": get_weather,
    "calculate": calculate,
}
