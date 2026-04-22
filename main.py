import random
lives = 10
win = 0
start = 0

print("Welcome to my number guessing game")
while start == 0:
  mode = input("Pick a mode (Easy, Medium, Hard or Expert): ")

  if mode == "easy" or mode == "Easy" or mode == "medium" or mode == "Medium":
    print("I am thinking of a number between 1-50")
    moding = "easy"
    start = 1
  elif mode == "hard" or mode == "Hard":
    print("I am thinking of a number between 1-100")
    moding = "hard"
    start = 1
  elif mode == "expert" or mode == "Expert":
    print("I am thinking of a number between 1-100")
    moding = "expert"
    start = 1
  elif mode != "easy" or mode != "Easy" or mode != "medium" or mode != "Medium" or mode != "hard" or mode != "Hard" or mode != "expert" or mode != "Expert":
    print("𝐏𝐥𝐞𝐚𝐬𝐞 𝐩𝐢𝐜𝐤 𝐚𝐧 𝐚𝐯𝐚𝐢𝐥𝐚𝐛𝐥𝐞 𝐦𝐨𝐝𝐞.")
  else:
    print("𝐏𝐥𝐞𝐚𝐬𝐞 𝐩𝐢𝐜𝐤 𝐚𝐧 𝐚𝐯𝐚𝐢𝐥𝐚𝐛𝐥𝐞 𝐦𝐨𝐝𝐞.")
    mode = input("Pick a mode (Easy, Medium, Hard or Expert): ")

if moding == "easy":
  secret_number = random.randint(1, 50)

if moding == "expert":
  secret_number = random.randint(1, 100)
  lives = lives - 5

if moding == "hard":
  secret_number = random.randint(1, 100)
  lives = lives - 3

if mode == "medium" or mode == "Medium":
  lives = lives - 3

while lives >= 1 and win == 0:
    print("Lives: " + str(lives))

    if moding == "easy":
      number = int(input("Guess a number 1-50: "))
    if moding == "hard":
      number = int(input("Guess a number 1-100: "))
    if moding == "expert":
      number = int(input("Guess a number 1-100: "))

    if number == secret_number:
      print("𝐘𝐎𝐔 𝐖𝐈𝐍!! 🎉")
      win = 1
    elif number < secret_number:
      print("The number is too low! Try again")
    elif number > 50 and moding == "easy":
      print("𝗣𝗶𝗰𝗸 𝗮 𝗻𝘂𝗺𝗯𝗲𝗿 𝟏-𝟓𝟎")
      lives += 1
    elif number > 100 and moding == "hard":
      print("𝗣𝗶𝗰𝗸 𝗮 𝗻𝘂𝗺𝗯𝗲𝗿 𝟏-𝟏𝟎𝟎")
      lives += 1
    else:
      print("The number is too high! Try again")

    lives -= 1

if lives == 0 and win == 0:
  print("THE NUMBER WAS: " + str(secret_number))
  print("𝒀𝒐𝒖 𝒍𝒐𝒔𝒆 ☹ 𝒕𝒓𝒚 𝒂𝒈𝒂𝒊𝒏")
