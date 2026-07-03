import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Import Dataset
df = pd.read_excel("icc_dataset.xlsx") 
print(df.head())

# Number Of Tournaments
print("Total Records: ",len(df)) 

# Number Of Columns
print("Total Columns: ",len(df.columns)) 
print(df.columns)

# Check Null Values
print(df.isna().sum()) 

# Tournament Types
print("Tournament Types:",df["Tournament"].unique()) 

# Years Covered
print("Years Covered From",df["Year"].min(),"to",df["Year"].max())

# Number Of Tournaments Held
tournaments = df["Tournament"].value_counts() 
print(tournaments)

# Bar Graph Of Tournament Count
tournaments.plot(kind="bar", color="maroon")
plt.title("Number Of ICC Tournaments")
plt.xlabel("Tournaments")
plt.ylabel("Count")
plt.show()

# Team Performance Analysis

# Total Trophies Won by Teams
wins = df["Winner"].value_counts()
print (wins)

# Most Successful Team
print("Most Successful Team:",wins.idxmax())

# Trophy Count Graph
wins.plot(kind="bar", color="darkblue")
plt.title("ICC Trophies Won By Teams")
plt.xlabel("Teams")
plt.ylabel("Count")
plt.show()

# Runner-Up Analysis
runnerup = df["Runner-up"].value_counts()
print(runnerup)

# Runner-Up Graph
runnerup.plot(kind="bar", color="green")
plt.title("Runner-Up Apperances")
plt.xlabel("Teams")
plt.ylabel("Count")
plt.show()

# Venue Analysis
venue = df["Venue"].value_counts()
print(venue)

# Graph
venue.plot(kind="bar", color="red")
plt.title("ICC Tournament Venues")
plt.xlabel("Host Country")
plt.ylabel("Number of Events")
plt.show()

# Player of the Tournament Analysis
player = df["Player_of_Tournament"].value_counts()
print(venue)

# Graph
player.plot(kind="bar", color="blue")
plt.title("Most Player Of The Tournament Awards")
plt.xlabel("Player")
plt.ylabel("Number of Awards")
plt.show()

# Players Who Performed in Finals Analysis
finalplayer = df["Match_Winner_Final"].value_counts()
print(venue)

# Graph
finalplayer.plot(kind="bar", color="darkorange")
plt.title("Final Match winning Performances")
plt.xlabel("Player")
plt.ylabel("Count")
plt.show()

# Summary
print("-----SUMMARY-----")
print("Most Successful Team:", wins.idxmax())
print("Most Frequent Host:", venue.idxmax())
print("Most Player of Tournament Awards:",player.idxmax())
print("Most Final Match Winning Player:",finalplayer.idxmax())
