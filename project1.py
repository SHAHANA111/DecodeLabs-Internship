responses = {
    "hello": "Hello! How can I help you today?",
    "hello!": "Hello! How can I help you today?",
    "hi": "Hi there!",
    "hey": "Hey! Nice to meet you.",
    "yes": "Nice , go on im here to talk",

    "how are you": "I'm doing great. Thanks for asking!",
    "how are you doing": "I'm doing great. Thanks for asking!",
    "who are you": "I am a rule-based AI chatbot.",

    "can you do math?" : "No, I cannot do Mathematics",

    "what is ai": "AI stands for Artificial Intelligence.",
    "what is python": "Python is a popular programming language.",
    "what is machine learning": "Machine Learning allows computers to learn from data.",

    "what is your purpose": "My purpose is to answer predefined questions.",
    "help": "You can ask me questions about AI, Python, or basic greetings.",

    "thanks": "You're welcome!",
    "thank you": "Glad I could help!",

    "good morning": "Good morning! Have a great day.",
    "good afternoon": "Good afternoon!",
    "good evening": "Good evening!",

    "what is your name": "My name is DecodeBot.",
    "where are you from": "I was created as part of an AI internship project.",

    "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs!",

    "what can you do": "I can answer a set of predefined questions.",
}
exit_commands = [
    "bye",
    "goodbye",
    "exit",
    "quit"
]


print("Hello! , How are you? , Anything you wanna talk about?")

while True:
    user_input = input("You:").lower().strip()
    if user_input in exit_commands:
        print("Quitting the chat. It was nice talking to you. Bye!")
        break
    
    print(responses.get(user_input,"Sorry, I dont understand. Plz try other commands."))


# my output 
#  python project1.py
# Hello! , How are you? , Anything you wanna talk about?
# You:yes
# Nice , go on im here to talk
# You:good morning
# Good morning! Have a great day.
# You:i want to play  
# Sorry, I dont understand. Plz try other commands.
# You:bye
# Quitting the chat. It was nice talking to you. Bye!
# PS D:\python_practice\DecodeLab> 