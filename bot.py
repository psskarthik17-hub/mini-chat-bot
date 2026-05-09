
import difflib
import random
import datetime

print("Hey!Nice to see your face buddy feel free to talk with me I ma a bot named MINI designed by karthik;;if you text like 'bye' then the chat ends rey so remaind it and ask what you want initally and after that you can say bye!!!!")

data = {
    "hi": [
        
        "Hello! Who is typing reyy?Anyways hello! how are you man/women? "
    ],

    "how are you": [
        "I am fine buddy thank you man for asking,you are the first person whom asked like how are you!",
        
    ],

    "what are you doing": [
        "nothing raaa waiting for your messages",
        
    ],

    "what is your name": [
        "I am the bot named 'MINI' designed by Karthik! .",
        
    ],

    "who made you": [
        "A legend made me 😎",
        "Someone with talent,he is MR.Karthik there is big paragraph for him to say but in my vision he is the one who make me to talk with you this much freely "
    ],

    "are you free": [
        "yeah, for your chat I am always free raa!",
        
    ],

    "do you love me": [
        "Haha no no I love only my creator(Karthik)",
       
    ],

    "joke": [
        "You asked for a joke... then looked in mirror  your face is a joke uuuuu soory for hurting aaaa ok then not jokes try something new raa? so enough raa say bye ra I want to stop the chat  hey hey you think its serious aaa this is the joke reyy if it isnt funny then .....leave it buddy !",
        
    ],

    "time": [],
    "date": [],

    "bye": [
        "ok then,thanks for chat with me buddy feel free to talk withme I am always there for you signing offf MINI by karthik",
        
    ]
}

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Bot:", random.choice(data["bye"]))
        break

    elif "time" in user:
        now = datetime.datetime.now().strftime("%I:%M %p")
        print("Bot: Time =", now)

    elif "date" in user:
        today = datetime.datetime.now().strftime("%d-%m-%Y")
        print("Bot: Date =", today)

    else:
        match = difflib.get_close_matches(user, data.keys(), n=1, cutoff=0.4)

        if match:
            print("Bot:", random.choice(data[match[0]]))
        else:
            print("Bot:Soory ra I dont understand man can you spell something different if also not comes the answer then ask another question try some simple questions please!! ")