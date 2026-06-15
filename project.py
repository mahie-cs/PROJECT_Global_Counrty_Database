# Hello hello! I'm back again. I was going to make a graph that is related to countries
# But it's not going as I planned. I was learning about that topic from DataCamp.
# At around 50% of the lessons, They asked me to pay for a subscription.
# The subscription is cheap enoung and I can buy it. But they are not giving me the option to pay monthly
# Instead they want me to buy it for a year. I don't know if I will keep studying there for a whole year.
# So i'm a little skeptical right now. I am looking for other options. I have stumbled accross W3schools.org
# I am currently learning there. Hopefully they will not try to ask me for a yearly subscription. I think they are free.
# Anyways, the country.csv is made using Gemini. I am not writing all that myself. I don't have that much free time.
#FreePalastine

import csv
import os

csv_filename = "country.csv"

print(
    """
 ██████╗ ██████╗ ██╗   ██╗███╗   ██╗████████╗██████╗ ██╗   ██╗
██╔════╝██╔═══██╗██║   ██║████╗  ██║╚══██╔══╝██╔══██╗╚██╗ ██╔╝
██║     ██║   ██║██║   ██║██╔██╗ ██║   ██║   ██████╔╝ ╚████╔╝ 
██║     ██║   ██║██║   ██║██║╚██╗██║   ██║   ██╔══██╗  ╚██╔╝  
╚██████╗╚██████╔╝╚██████╔╝██║ ╚████║   ██║   ██║  ██║   ██║   
 ╚═════╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═╝   ╚═╝   
"""
)
print("WELCOME TO THE GLOBAL COUNTRY DATABASE\n------------------------------------------")
# Learned this in C from CS50x. Found the python version fron THE INTERNET!
if not os.path.exists(csv_filename):
    print(f"Error: The file '{csv_filename}' was not found in this folder.")
    print("Please make sure you have created the CSV file and named it correctly.")
    exit()

while True:
    print("\nMAIN MENU\n[1] Search Country by First Letter\n[2] Exit Program")
    choice = input("Select an option (1 or 2): ").strip()

    if choice == "2":
        print("\nThank you for using the Global Country Database. Goodbye!")
        break
    elif choice != "1":
        print("Invalid choice. Please enter 1 or 2.")
        continue

    while True:
        letter = input("\nEnter the first letter of the country: ").strip().upper()
        if len(letter) != 1 or not letter.isalpha():
            print("Invalid input. Please enter exactly one alphabetic letter.")
            continue
        else:
            break

# Again I must thank CS50x for this. Just had to look for the python version
    matching_countries = []

    with open(csv_filename, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Country"].upper().startswith(letter):
                matching_countries.append(row)

    if not matching_countries:
        print(f"\nNo countries found starting with the letter '{letter}'.")
        continue

    print(f"\nCountries starting with '{letter}':")
    for index, country_dict in enumerate(matching_countries, start=1):
        print(f"[{index}] {country_dict['Country']}")

    selection = input(f"\nChoose a country by its number (1-{len(matching_countries)}): ").strip()
    
    if not selection.isdigit():
        print("Invalid input. Selection must be a number.")
        continue
        
    selection_idx = int(selection) - 1

    if selection_idx < 0 or selection_idx >= len(matching_countries):
        print("Invalid selection number. Returning to main menu.")
        continue

    selected_country = matching_countries[selection_idx]
    country_name = selected_country['Country'].upper()

# I don't care if my future job recruter stubmles on to this and declines mmy application.
# I'm not gonna work for those who support war criminals.
# They will likely overwork me, treat me like garbadge and throw me out to save money anyway. It's better to not work in such environment.

    if country_name == "ISRAEL":
        print("\n==========================================")
        print("Behold, a false nation.\nA land made up of stolen land. A land built on the graves of innocent people.\nA land that has caused nothing but suffering and death to the people of Palestine\nand it's neighbors.\nAs a human and a student of the proud country of Bangladesh,\nI cannot stand idly by while this land of injustice and oppression is celebrated.\nI urge you to educate yourself on the truth.\nI and the people of Bangladesh stand with the people of Palestine.")
        print("==========================================")
        continue

    print("\n==========================================")
    print(f"COUNTRY PROFILE: {selected_country['Country']}")
    print("==========================================")
    print(f"Capital:                {selected_country['Capital']}")
    print(f"Mainly Spoken Language: {selected_country['Main Language']}")
    print(f"Total Population:       {selected_country['Population']}")
    print(f"Continent:              {selected_country['Continent']}")
    print(f"GDP:                    {selected_country['GDP']}")
    print(f"GDP Per Capita:         {selected_country['GDP per Capita']}")
    print(f"Average Life Expectancy:{selected_country['Average Life Expectancy']}")
    print("==========================================")
