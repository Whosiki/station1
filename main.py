allowed=set("123")
userchoice="4"
while True:
    userchoice = input("Choose the story [1-3]: ")
    try:
        intuserchoice=int(userchoice)
    except ValueError:
        continue
    if set(userchoice)-allowed or intuserchoice>3 or intuserchoice<1:
        continue
    break
ui=[]
if int(userchoice)==1:
    uv=["Number","Measure of time","Mode of Transportation","Adjective","Adjective","Noun","Color","Part of the Body","Verb","Number","Noun","Noun","Part of the Body","Verb","Noun","Adjective","Silly Word","Noun"]
elif int(userchoice)==2:
    uv=["Proper Noun","Person’s Name","Noun","Adjective","Feeling","Verb","Adjective","Feeling","Animal","Verb","Color","Verb","Adverb","Number","Measure of Time","Color","Animal","Number","Silly Word","Noun"]
elif int(userchoice)==3:
    uv=["Proper Noun","Person’s Name","Adjective","Color","Animal","Place","Adjective","Magical","Creature","Plural","Adjective","Magical Creature","Plural","Room in a House","Noun","Noun","Noun","Plural","Adjective","Noun","Plural","Number","Measure of time","Verb","Adjective Noun"]
counter=len(uv)
while counter>0:
    while True:
        answer=input(f"Input {uv[len(uv)-counter]}: ")
        if not answer:
            print("Blank input! Try again.")
            continue
        if uv[len(uv)-counter]=="Number":
            try:
                answer=int(answer)
            except ValueError:
                print("Not a Number! Try again.")
            else:
                break
        elif not set(answer)-set("1234567890"):
            print("Numeric input! Try again.")
        else:
            break

    ui.append(answer)
    counter-=1
if int(userchoice)==1:
    print(f"It was about {ui[0]} {ui[1]} ago when I arrived at the hospital in a {ui[2]}. The hospital is a/an {ui[3]} place, there are a lot of {ui[4]} {ui[5]} here. There are nurses here who have {ui[6]} {ui[7]}. If someone wants to come into my room I told them that they have to {ui[8]} first. I’ve decorated my room with {ui[9]} {ui[10]}. Today I talked to a doctor and they were wearing a {ui[11]} on their {ui[12]}. I heard that all doctors {ui[13]} {ui[14]} every day for breakfast. The most {ui[15]} thing about being in the hospital is the {ui[16]} {ui[17]} ! ")
if int(userchoice)==2:
    print(f"This weekend I am going camping with {ui[0]} {ui[1]}. I packed my lantern, sleeping bag, and {ui[2]}. I am so {ui[3]} {ui[4]} to {ui[5]} in a tent. I am {ui[6]} {ui[7]} we might see a(n) {ui[8]}, I hear they’re kind of dangerous. While we’re camping, we are going to hike, fish, and {ui[9]}. I have heard that the {ui[10]} lake is great for {ui[11]}ing. Then we will {ui[12]}ly hike through the forest for {ui[13]} {ui[14]}. If I see a {ui[15]} {ui[16]} while hiking, I am going to bring it home as a pet! At night we will tell {ui[17]} {ui[18]} stories and roast {ui[19]} around the campfire!! ")
if int(userchoice)==3:
    print(f"Dear {ui[0]} {ui[1]}, I am writing to you from a {ui[2]} castle in an enchanted forest. I found myself here one day after going for a ride on a {ui[3]} {ui[4]} in {ui[5]}. There are {ui[6]} {ui[7]} {ui[8]} and {ui[9]} {ui[10]} {ui[11]} here! In the {ui[12]} there is a pool full of {ui[13]}. I fall asleep each night on a {ui[14]} of {ui[15]} {ui[16]} and dream of {ui[17]} {ui[18]} {ui[19]}. It feels as though I have lived here for {ui[20]} {ui[21]}. I hope one day you can visit, although the only way to get here now is {ui[22]}ing on a {ui[23]} {ui[24]}!!")