allowed=set("123")
userchoice="4"
while set(userchoice)-allowed:
    userchoice = input("Choose the story [1-3]")
ui=[]
if int(userchoice)==1:
    uv=["Number","Measure of time","Mode of Transportation","Adjective","Adjective2","Noun","Color","Part of the Body","Verb","Number2","Noun2","Noun3","Part of the Body 2","Verb","Noun4","Adjective3","Silly Word","Noun"]
if int(userchoice)==2:
    uv=["Number","Measure of time","Mode of Transportation","Adjective","Adjective2","Noun","Color","Part of the Body","Verb","Number2","Noun2","Noun3","Part of the Body 2","Verb","Noun4","Adjective3","Silly Word","Noun"]
if int(userchoice)==3:
    uv=["Number","Measure of time","Mode of Transportation","Adjective","Adjective2","Noun","Color","Part of the Body","Verb","Number2","Noun2","Noun3","Part of the Body 2","Verb","Noun4","Adjective3","Silly Word","Noun"]
counter=len(uv)
while counter>0:
    answer=input(f"Input {uv[len(uv)-counter]}")
    ui.append(answer)
    counter-=1
if int(userchoice)==1:
    print(f"It was about {ui[0]} {ui[1]} ago when I arrived at the hospital in a {ui[2]}. The hospital is a/an {ui[3]} place, there are a lot of {ui[4]} {ui[5]} here. There are nurses here who have {ui[6]} {ui[7]}. If someone wants to come into my room I told them that they have to {ui[8]} first. I’ve decorated my room with {ui[9]} {ui[10]}. Today I talked to a doctor and they were wearing a {ui[11]} on their {ui[12]}. I heard that all doctors {ui[13]} {ui[14]} every day for breakfast. The most {ui[15]} thing about being in the hospital is the {ui[16]} {ui[17]} ! ")
if int(userchoice)==2:
    print(f"It was about {ui[0]} {ui[1]} ago when I arrived at the hospital in a {ui[2]}. The hospital is a/an {ui[3]} place, there are a lot of {ui[4]} {ui[5]} here. There are nurses here who have {ui[6]} {ui[7]}. If someone wants to come into my room I told them that they have to {ui[8]} first. I’ve decorated my room with {ui[9]} {ui[10]}. Today I talked to a doctor and they were wearing a {ui[11]} on their {ui[12]}. I heard that all doctors {ui[13]} {ui[14]} every day for breakfast. The most {ui[15]} thing about being in the hospital is the {ui[16]} {ui[17]} ! ")
if int(userchoice)==3:
    print(f"It was about {ui[0]} {ui[1]} ago when I arrived at the hospital in a {ui[2]}. The hospital is a/an {ui[3]} place, there are a lot of {ui[4]} {ui[5]} here. There are nurses here who have {ui[6]} {ui[7]}. If someone wants to come into my room I told them that they have to {ui[8]} first. I’ve decorated my room with {ui[9]} {ui[10]}. Today I talked to a doctor and they were wearing a {ui[11]} on their {ui[12]}. I heard that all doctors {ui[13]} {ui[14]} every day for breakfast. The most {ui[15]} thing about being in the hospital is the {ui[16]} {ui[17]} ! ")