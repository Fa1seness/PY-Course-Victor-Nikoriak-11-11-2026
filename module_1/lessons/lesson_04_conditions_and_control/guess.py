import sys

SECRET = 13
n=10

if len(sys.argv) !=2:
    print("Використання: python guess.py <кількість спроб>")
elif not sys.argv[1].isdigit():
    print ("Використання: python guess.py <кількість спроб>")
else:
    atempts_left = int(sys.argv[1])
    while atempts_left>0:
        guess_text = input("Твоє число: ").strip()
        if not guess_text.isdigit():
            print("Потрібне ціле число")
            continue
        guess= int(guess_text)
        if guess == SECRET:
            print("Вгадав!")
            break
        if SECRET > guess:
            print("Більше")
        else:
            print("Менше")
        atempts_left = atempts_left-1
    else:
        print ("Спроби закінчились. Було загадано: 13")

