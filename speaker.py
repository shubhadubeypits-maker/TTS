import pyttsx3

# 1. Initialize the text-to-speech engine
engine = pyttsx3.init()

# 2. Customize voice settings (optional)
engine.setProperty('rate', 160)    # Speed of speech (default is around 200)
engine.setProperty('volume', 1.0)  # Volume (0.0 to 1.0)

print("--- Text-to-Speech Converter ---")
print("Type 'exit' to quit.\n")

# 3. Create a loop so you can make it speak multiple times
while True:
    text = input("What should I say? ")
    
    if text.lower() == 'exit':
        engine.say("Goodbye!")
        engine.runAndWait()
        break
        
    # Queue the text and speak it out loud
    engine.say(text)
    engine.runAndWait()
