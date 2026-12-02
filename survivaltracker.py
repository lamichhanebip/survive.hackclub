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
if daily_water_ration >= 12: 
    print("A daily water ration of " + str(daily_water_ration)+ " is past the range of healthy and trending towards unhealthy. Consuming 12 or more water bottles a day is purely excessive and will begin to damage your kidneys because of the excess your body is consuming. A 200lbs 6 foot 4 inch man in heavy intensity outdoor hikinig and camping situations only spends about 6 liters of water, if you are less than that, you should definatly not be drinking this much water.If you have extra that is good, but there is no need to drink this much water")

elif daily_water_ration >= 6:
    print("A daily water ration of " + str(daily_water_ration) + " is a very healthy daily water bottle ration. In hiking situations it is expected to burn more water in sweat daily then usual, so it is often recommend to have 3+ liters of water to make sure you are able to survive the harsh conditions, great job packing!")
elif 4 <= daily_water_ration < 6:
    print("A daily water ration of " + str(daily_water_ration) + " is a adequete maintance level for water intake. In hiking situations it is expected to burn more water in sweat and other activities than usual, you are right under this level. Please consider finding more water or you will find yourself often thirsty. More imporatntly at this level make sure you are properly rationing as if you are not you could be at risk of a lot of problems.")
else:
    print("A daily water ration of " + str(daily_water_ration) + " is [bold red on black]EXREMELY RISKY FOR ALL OUTDOOR ACTVITIES[/]. In outdoor camping situations it is expected to burn more water in sweat and other activities than usual, YOU ARE IN THE DANGER ZONE. With less than 2 liters of water consumption a day in a hot environment you might not even be able to survive a week. Please seek help immediatly and abort this camping trip if it even longer than a few days.")

#Second MRE safety hazzards. 
if 4 <= daily_mre_ration:
    print("A daily MRE ration of " + str(daily_mre_ration)+ " exceeds the very healthy amount for an MRE ration and goes into the territory. " + str(daily_mre_ration) + " A 6 food 4 inch 200 lbs male with heavy daily intense exercise only requires around 3900 calories to maintain weight. If you are not bigger a 6'4 200 lbs man than this simply just unhealthy and will hurt your body. 4 or more daily MRE rations is 5000+ daily calories. This is simply past the range of neccessary for survival and is trending towards the levels of unhealthy eating. It is good to have extra, but you shouldn't be eating all of them")

elif 2.25<= daily_mre_ration:
    print("A daily MRE ration of " + str(daily_mre_ration) + " is a very healthy MRE ration and sits near the daily recommend 2.5 for adult hikers for food and nutrition intake. 2.5 MRE's a day is arount 3125 calroies which is very healthy for campers and hikers all alike. 3125 calories lets adults function at a high level as the have an adequite amount of calories needed for survival in the wilderness and other camping situations.")

elif 1.5 <= daily_mre_ration < 2.25:
    print("A MRE ration of " + str(daily_mre_ration) + " is a adequete maintance level for food and nutrition intake. In a hiking situation it is expected that you burn more calories than often 1750-2800. It is recommened that you eat more than this as men require on average 2500 calories for maintanence and women require around 2000. This is adequite but may not be perfectly suited for heavy hiking and will make you definatly feel hungry. It should not be continued over a long period of time.")

else:
    print("A daily MRE intake " + str(daily_mre_ration) + " is [bold red on black]EXREMELY RISKY FOR ALL OUTDOOR ACTVITIES[/]. An average daily MRE intake of less than 1.5 MRE's is well under the amount of maintaince calories needed for both men and womne. Males on average require 2500 calories for maintanence and women need around 2000 daily calroies. 1.5 or less MRE's have less than 1875 calories. This is much lower than the male recommended daily caroies and lower than the female recommended calories. When it is recommended to eat more during a camping/hiking triip you are eating considerbly less. This will lead to a lot of extra sideffects and over time may lead to death. PLEASE SEEK HELP and condiering aborting this camping trip or buying more MRE's immediately.")

water_needed = ""
mre_needed = ""
#Next we will calculate what IS needed to for healthy circumstances 
if daily_water_ration< 6 or daily_mre_ration < 2.25:
    if daily_water_ration < 6:
        water_needed = "bottles of water"
    if daily_mre_ration < 2.25:
        mre_needed = "MRE's"
    if daily_mre_ration < 2.25 and daily_water_ration < 6: 
        water_needed = "bottles of water and "
        mre_needed = "MRE's"

    extra = get_yes_no("Do you want to calculate how much " + water_needed + mre_needed + " you would need \nto have a healthy safe camping trip? ")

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

    if not daily_mre_ration >= 4 and not daily_water_ration >= 12: 
        print("[bold blue on black] Thank you so much for using Surival Tracker[/]")

water_needed= ""
mre_needed = ""
if daily_mre_ration >= 4 or daily_water_ration >= 12: 

    if daily_water_ration >= 12:
        water_needed = "bottles of water"
    if daily_mre_ration >= 4:
        mre_needed = "MRE's"
    if daily_mre_ration >= 4 and daily_water_ration >= 12: 
        water_needed = "bottles of water and "
        mre_needed = "MRE's"

    excess = get_yes_no("Do you want to calculate how much excess " + water_needed + mre_needed + " you have? ")

    if excess == False:
        print("[bold blue on black] Thank you so much for using Survival Tracker[/]")
        exit()

    mre_excess = 0 
    water_excess = 0 
    if daily_mre_ration >= 4: 
        mre_excess = round(amount_of_mres - (2.5 * Planned_Camp * amount_of_people) ,1) 

    if daily_water_ration >= 12:
        water_excess = round(bottles_of_water - (6 * Planned_Camp * amount_of_people), 1) 

    print("Based on your inputs of bringing " + str(bottles_of_water) + " and " + str(amount_of_mres) + " here is our calculation of how much excess you have")

    data_excess = [
        ["Bottles of Water", water_excess],
        ["Amount of MREs", mre_excess]
    ]

    header_excess = ['Resource',"Amount of Resource"]

    print(tabulate(data_excess, headers= header_excess, tablefmt='grid'))

    print("We know that having excess is safe but here is our project excess. If needed please cut down on the items you are planning to bring to this camping trimp.")

    print("[bold blue on black] Thank you so much for using Surival Tracker[/]")

if not daily_mre_ration >= 4 and not daily_water_ration >= 12 and not daily_water_ration< 6 and not daily_mre_ration < 2.25:
    print("[bold blue on black] Thank you so much for using Surival Tracker[/]")
