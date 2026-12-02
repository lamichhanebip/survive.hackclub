#importing chart maker
from tabulate import tabulate
from word2number import w2n
from rich import print

#defininat a function that makes SURE we get an input
def get_number(prompt):
    while True: 
        userinput = input(prompt)
        
        try:
            value = float(userinput)
        except ValueError:
            try: 
                value = float(w2n.word_to_num(userinput))
            except ValueError: 
                print("Incorrect Syntax, please either enter or correctly spell a number")
                continue 
        
        if value < 0: 
            print("The value is less then zero, this should not occur, please try again")
            continue

        return value

def get_number_not0(prompt):
    while True: 
        userinput = input(prompt)
        
        try:
            value = float(userinput)
        except ValueError:
            try: 
                value = float(w2n.word_to_num(userinput))
            except ValueError: 
                print("Incorrect Syntax, please either enter or correctly spell a number")
                continue 
        
        if value <= 0: 
            print("The value is less then or equal to zero, this should not occur, please try again")
            continue

        return value

#Defination of a function that will make it sure I get a yes or no 
def get_yes_no(prompt):
    while True: 
        userinput = input(prompt).lower().strip()
        if userinput in ['yes', 'y', 'yeah', 'yea', 'true']:
            return True
        if userinput in ['no', 'nah', 'nope', 'no', 'thanks', 'false']:
            return False
        else:
            print("Incorrect, syntax, please enter yes or no")


#defining variables to measure how long we can survive.
bottles_of_water = get_number("How many 500ml water bottles do you have? ")
amount_of_mres = get_number("How many MREs do you have ")
amount_of_people = 1+int(get_number("How many extra people are you camping with "))

#defining paramaters for survival 
healthy_water_days = round(bottles_of_water/(6*amount_of_people),1)
maintenance_water_days = round(bottles_of_water/(4*amount_of_people),1)
unhealthy_water_days = round(bottles_of_water/(2*amount_of_people),1) 

healthy_mre_days = round(amount_of_mres/(2.5*amount_of_people), 1)
maintenance_mre_days = round(amount_of_mres/(1.5*amount_of_people), 1)
unhealthy_mre_days = round(amount_of_mres/(1*amount_of_people), 1)

#creating data table to showcase data
data_days = [
    ["Healthy Water Survival", healthy_water_days, "Healthy MRE survival", healthy_mre_days],
    ["Maintenance Water Days", maintenance_water_days, "Maintenance MRE days", maintenance_mre_days],
    ["Unhealthy Water Days", unhealthy_water_days, "Unhealthy MRE days", unhealthy_mre_days]
]
headers_days = ["Wellness","Days Survived", "Wellness", "Days Survived"]

print(tabulate(data_days, headers = headers_days, tablefmt="grid" ))
print("*this graph was made by rounding to the nearest tenth for " + str(int(amount_of_people)) + " individuals")

#Next we calculate perperson rations 
Planned_Camp = get_number_not0("How many days are you planning on camping? ")


daily_water_ration = round(bottles_of_water/(Planned_Camp* amount_of_people),1)
daily_mre_ration = round(amount_of_mres/(Planned_Camp* amount_of_people),1)

data_daily_ration = [
    ["Water Ration", daily_water_ration],
    ["MRE ration", daily_mre_ration]
    ]
headers_daily_ration = ["Daily Ration", "Amount per day "]

print(tabulate(data_daily_ration, headers= headers_daily_ration, tablefmt="grid"))

#Next we find the possible health hazzards with these current ration sizes. 
print("[bold black on yellow]IMPORTANT SAFETY DISCLOSURES PLEASE READ [/]")

#First water safety hazzards. 
if daily_water_ration >= 6:
    print("A daily water ration of " + str(daily_water_ration) + " is a very healthy daily water bottle ration. In hiking situations it is expected to burn more water in sweat daily then usual, so it is often recommend to have 3+ liters of water to make sure you are able to survive the harsh conditions, great job packing!")
elif 4 <= daily_water_ration < 6:
    print("A daily water ration of " + str(daily_water_ration) + " is a adequete maintance level for water intake. In hiking situations it is expected to burn more water in sweat and other activities than usual, you are right under this level. Please consider finding more water or you will find yourself often thirsty. More imporatntly at this level make sure you are properly rationing as if you are not you could be at risk of a lot of problems.")
else:
    print("A daily water ration of " + str(daily_water_ration) + " is [bold red on black]EXREMELY RISKY FOR ALL OUTDOOR ACTVITIES[/]. In outdoor camping situations it is expected to burn more water in sweat and other activities than usual, YOU ARE IN THE DANGER ZONE. With less than 2 liters of water consumption a day in a hot environment you might not even be able to survive a week. Please seek help immediatly and abort this camping trip if it even longer than a few days.")

#Second MRE safety hazzards. 
if 2.25<= daily_mre_ration:
    print("A daily MRE ration of " + str(daily_mre_ration) + " is a very healthy MRE ration and sits near the daily recommend 2.5 for adult hikers for food and nutrition intake. 2.5 MRE's a day is arount 3125 calroies which is very healthy for campers and hikers all alike. 3125 calories lets adults function at a high level as the have an adequite amount of calories needed for survival in the wilderness and other camping situations.")

elif 1.5 <= daily_mre_ration < 2.25:
    print("A MRE ration of " + str(daily_mre_ration) + " is a adequete maintance level for food and nutrition intake. In a hiking situation it is expected that you burn more calories than often 1750-2800. It is recommened that you eat more than this as men require on average 2500 calories for maintanence and women require around 2000. This is adequite but may not be perfectly suited for heavy hiking and will make you definatly feel hungry. It should not be continued over a long period of time.")

else:
    print("A daily MRE intake " + str(daily_mre_ration) + " is [bold red on black]EXREMELY RISKY FOR ALL OUTDOOR ACTVITIES[/]. An average daily MRE intake of less than 1.5 MRE's is well under the amount of maintaince calories needed for both men and womne. Males on average require 2500 calories for maintanence and women need around 2000 daily calroies. 1.5 or less MRE's have less than 1875 calories. This is much lower than the male recommended daily caroies and lower than the female recommended calories. When it is recommended to eat more during a camping/hiking triip you are eating considerbly less. This will lead to a lot of extra sideffects and over time may lead to death. PLEASE SEEK HELP and condiering aborting this camping trip or buying more MRE's immediately.")

#Next we will calculate what IS needed to for healthy circumstances 
if daily_water_ration< 6 or daily_mre_ration < 2.25:
    extra = get_yes_no("Do you want to calculate how much extra materials you would need to have a healthy safe camping trip? ")

    if extra == False: 
        print("[bold blue on black] Thank you so much for using Survival Tracker[/]")
        exit()

    water_needed_healthy = 0 
    mre_needed_healthy = 0 
    if daily_water_ration < 6:
        water_needed_healthy = round((Planned_Camp * 6 * amount_of_people) - bottles_of_water)
    
    if daily_mre_ration<2.25:
        mre_needed_healthy = round((Planned_Camp * 2.5 * amount_of_people) - amount_of_mres,1)

    if extra == True:
        print("Based on your inputs of bringing " + str(bottles_of_water) + " and " + str(amount_of_mres) + " here are our recommendations for what you should buy for a healthy safe camping trip.")

    data_recommended_amount_of_water = [
        ["Bottles of Water", water_needed_healthy],
        ["Amount of MREs", mre_needed_healthy]
    ]

    header_recommended_amount_of_water = ['Resource Needed','Amount Needed']
    

    print(tabulate(data_recommended_amount_of_water, headers= header_recommended_amount_of_water, tablefmt= "grid"))

    print("please consider buying these extra materials for your camping trip to stay safe and healthy, it is imperative that you are prepared and ready for this trip")
    
#goodbye message for people who are healthy in both categories.
else: 
    print("[bold blue on black] Thank you so much for using Surival Tracker[/]")



