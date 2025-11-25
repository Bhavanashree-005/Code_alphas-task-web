import random
import datetime

def get_time_based_greeting():
    hour = datetime.datetime.now().hour
    if hour < 12:
        return "Good morning!"
    elif hour < 18:
        return "Good afternoon!"
    else:
        return "Good evening!"

def chatbot():
    print("Chatbot: Hello! I'm your assistant. Type 'bye' to exit.")
    
    user_name = None
    
    greetings = ["hi", "hello", "hey", "hai"]
    mood_questions = ["how are you", "how r u", "how are you doing"]
    
    responses_greeting = [
        "Hi there!",
        "Hello! Nice to see you.",
        "Hey! How can I help you?",
        "Hello! " + get_time_based_greeting()
    ]
    
    responses_mood = [
        "I'm good! What about you?",
        "Feeling great! Thanks for asking.",
        "I'm doing amazing!",
    ]

    while True:
        user = input("You: ").lower().strip()

        # Exit condition
        if user == "bye":
            print("Chatbot: Goodbye! Have a great day!")
            break

        # Ask for user name
        if "my name is" in user:
            user_name = user.replace("my name is", "").strip()
            print(f"Chatbot: Nice to meet you, {user_name}!")
            continue

        # Greeting responses
        if user in greetings:
            print("Chatbot:", random.choice(responses_greeting))
            continue

        # Mood responses
        if user in mood_questions:
            print("Chatbot:", random.choice(responses_mood))
            continue

        # If user said their name earlier
        if user_name and ("who am i" in user or "what is my name" in user):
            print(f"Chatbot: You told me your name is {user_name}!")
            continue
        
        # Small talk
        if user == "what can you do":
            print("Chatbot: I can chat with you, tell the time, remember your name, and more!")
            continue
        
        if "time" in user:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            print(f"Chatbot: The current time is {current_time}.")
            continue

        if "date" in user:
            today = datetime.date.today().strftime("%B %d, %Y")
            print(f"Chatbot: Today’s date is {today}.")
            continue

        # Default response
        print("Chatbot: Sorry, I didn’t understand that. Try asking something else!")

# Run chatbot
chatbot()
