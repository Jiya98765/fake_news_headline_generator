#import random module
import random 
list_subject = ["mogli the cartune",
                "python language",
                "aminal ",
                "group of manky",
                "group of childranes"
                "childhood memory"
                ]
list_action = [ "plya criket",
                "intresting part of life",
                "ride a bike ",
                "littel manky is so funny",
                "play music",
                "is so beutifull"
                ]

list_place = [ "in the school graund",
                "in B.tech course",
                "this is so funny moment",
                "in my garden",
                "in school function",
                "in my grendmother home "
                ]
# File open in append mode (add new headlines without deleting old)
file = open("headlines.text","a")

while True:
    subject = random.choice(list_subject)
    action = random.choice(list_action)
    place = random.choice(list_place)

    headline = f"Breaking news : {subject} {action} {place}"

    print("\n",headline)

    user_input = input("you want to another headline yes/no :").strip().lower()
    if user_input =='no':
        break

    file.write(headline + "\n")

print("thank you for using this funny headline generator !")

file.close()