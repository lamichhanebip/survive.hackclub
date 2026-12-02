survival tracker!!!!! 

Welcome to survivaltracker.py. Survivaltracker.py can be used by campers and eveyrone interested in nature and such to explore while being safe. 

Survival tracker Discription: 

To start off first I imported a few librarys to make my code better. I imported tabulate library to add cool tables for my results. I imported word2number to make it easier to decipher letter to numbers in code and to actually be able to find answers and try to make it easier for the user. Finally I imported print from the rich library which let me highlight important safety instructions which is the main reason for even making survival tracker. 

Next, I defined a few functions that would let me get accurate data from user responses. I defined the functions get_number and also get_yes_no which let me get actual numbers and boolean responses from questions you ask as there can be a lot of user error at times. 

In survival tracker at first the user is prompted to input the amount of water bottles and MRE's they have. Water and Food account for the biggest and most important things in the case of wilderness survival and that is why I chose the narrow down on those main needs for this project. After that they are also asked how much people they are camping with, this lets the computer know how many ways each of the resources need to be split. After this I use data provided by the internet to calculate how much of each resource somone needs to live properly and healthily. 

For water I found a safe liberal amount is around 6 or more bottles, adequite would be 4 or more bottles, and an unhealthy and potentially dangerious amount would be 2 or less bottles. 
For MRE's I found a safe liberal amount to be around 2.5 or more MRE's, an adequite amount to be around 1.5 or more MRE's, and an unhealthy ammount would be less than 1.5 MRE's.

All of this is really important to calculate beforehand which is one of the reasons I made Survival Tracker. I go camping often and I know that without the correct materials a camping trip that was supposed to be fun could end up being a lot worse than expected. This is why having all the correct amount of food and water is nesscary. 

Next, the computer divides the MRE's by the Liberal, Adequite, and Unhealthy amounts of MRE's required and then again divides it by the amount of people. The same method is done to the 500ml bottles of watter. This is then printed on a nice graph using the tabulate library. The user can now easily see how many days they can live with the amount of water and MRE's they have.

Next, the computer divides asks how much days the camper is planning on camping. The computer than calculates the amount of daily rations for food and water each person gets. This lets the user see the data from a different point of view. Instead of seeing how much days their resources can last they see the amount of resources each person can get each day. This is really important information. Lets say someone was actually at a camp ground and they couldn't leave when they are using Surival Tracker. This would let them see how much they can have per day without running out of resources early causing a potential catastrophy. 

After providing the amount of daily rations the computer than again performs calculations about if the amount of daily rations for food and water they are actually getting is adequite to live on. For this I prepared 6 different messages. 3 for water (good amounts, adequite, unhealthy) and 3 for food (good amounts, adquite, unhealthy). The computer gives you 2 messages depending on what daily rations for water and food. 

The messages are carefully written and the unhealthy ones are especially given precausion as especially a unhealthy range amount of water can actually lead to death within a few days in hot areas. This is why I imported print from the rich liberary because it lets me highlight things in the text which make them stnad out. I included highlights on the extreme risk warnings for both  MRE's and the Waterintake.

Next survival tracker asks you if you want to see what extra materials you would need to have a safe camping trip. Note this question is only asked if you are not healthy in both categories and you are in adequite or unhealty. If you are healthy in both categories you are just served with a "Thank you so much for using Survival Tracker" Message. If you are adequate or unhealthy in any of the categories and you say yes to the question the computer will calculate what resouces you need. It does this by multiplying the days you are camping by the amount of people who you are camping with and finally multiplying by the healthy amount for the resources and displaying it on a cool graph.

Finally the survival tracker asks if you want to see the excess materials you have. In camping it is necessary to carry backup materials but too much backup materials can be tiresome and not really the best in a long camping trip. The most efficient way to camp is to carry what you need and just a little extra. The problem is when people go camping they can often carry too much extra if they are unexpereinced. Survival tracker subtracts how much they need and a little extra for their group/population size and trip length from the amount brought to estimate how much is excess and not necssessary. 

At the end of the program you are greated with a nice welcome text. 
Thank you for reading!

Getting Started: 
to run survivaltracker.py you need to have a computer that can run python, you need to also use your terminal to install tabulate from tabulate, w2n from word2number, and finally print from rich.

to execute this program all you need to do is click the run button in any complier you are using and make sure you have all the librarys installed and imported. 

HELP:
If anyone has any problems with this program fill free to reach out to my email
lamichhanebipulz@gmail.com 
I am happy to seek results and feedback from this program!

Authors: 
Bipul Lamichhane
@lamichhanebip

Version History 
    1.0 inital release 

Liscence: 
anyone can use this program just make sure to shout me out if you do!