import datetime

bot_name = "Doremon" 

print(f"--- {bot_name} Chatbot System ---")
print(f"Status: Online. Type 'exit' to terminate the session.\n")

while True:
    
    msg = input("You: ").lower().strip()


    if msg in ["hi", "hello", "hey"]:
        print(f"{bot_name}: Hello! How can I assist you today?")

    
    elif "how are you" in msg:
        print(f"{bot_name}: I am fine. Thank you for asking! How are you?")

    
    elif "time" in msg:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print(f"{bot_name}: The current time is {current_time}.")

    
    elif "date" in msg or "today" in msg:
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        print(f"{bot_name}: Today is {current_date}.")

    
    elif "what can you do" in msg or "help" in msg:
        print(f"{bot_name}: I can chat with you.")


    elif "who are you" in msg or "your name" in msg:
        print(f"{bot_name}: I am {bot_name}, a Python-based virtual assistant.")

    elif "who created you" in msg:
        print(f"{bot_name}: I was programmed using Python to demonstrate conditional logic by Harshit.")

    
    elif "favorite color" in msg:
        print(f"{bot_name}: I don't have eyes, but I prefer the look of clean code.")

    
    elif "weather" in msg:
        print(f"{bot_name}: I cannot check live weather yet, but it's always a good day for coding!")

    
    elif msg in ["exit", "bye", "quit", "stop"]:
        print(f"{bot_name}: Goodbye Boss.")
        break

    
    else:
        print(f"{bot_name}: I am sorry, I do not have a response for that")