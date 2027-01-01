from google import genai
from getpass import getpass

api_key = getpass("Enter your Gemini API key: ")
client = genai.Client(api_key=api_key)

print("Welcome to AI Shopping Assistant!")

while True:
    query = input("\nWhat do you want to buy? (type exit to quit): ")

    if query.lower() == "exit":
        print("Thank you for shopping!")
        break

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=f"""You are a helpful shopping assistant.
        Recommend suitable products based on this request:
        {query}
        Ask about budget or preferences if needed.
        Do not invent current prices or product availability."""
    )
    print("\nShopping Assistant:", response.text)
