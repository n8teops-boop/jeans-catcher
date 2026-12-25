from listings import jeans_listings
from filters import filter_jeans
from constants import VALID_FITS, VALID_GENDERS

print("Welcome to Jeans Catcher!")
print()

while True: 
    try:
        budget = float(input("What's your budget? "))
        if budget <= 0:
            print("Budget must be greater than zero.")
            continue
        break
    except ValueError:
        print("Enter a real number.")
while True:
    gender = (input("Please select Men's, Women's, or Both? ")).lower().strip()
    if gender not in VALID_GENDERS:
        print("Enter a real gender.")
    else:
        break

    
   

waist_sizes = []
while True:
    try:
        waist = input("What is your waist size? ")
        if waist == "Done" or waist == "done":
            break
        waist = int(waist)
        if 23 <= waist <= 72:
            waist_sizes.append(waist)
        else:
            print("Enter waist values from 23 and 72.")
            
    except ValueError:
        print("Enter real waist size number.")


preferred_jeans = []
while True: 
    jeans = input("What's your preferred fit? ").lower().strip()
    if jeans == "done":
            break
    if jeans in VALID_FITS:
        preferred_jeans.append(jeans)
    else:
        print("Enter valid jeans.")
    

user_preferences = {"budget": budget, 
                    "gender": gender,
                    "waist": waist_sizes, 
                    "preferred jeans": preferred_jeans}

matches = filter_jeans(jeans_listings, user_preferences)

print()
print("========== Matching Jeans ==========")
print()
if not matches:
    print("No matching jeans found.")

for m in matches:
    print(f"{m["brand"]} | ${m["price"]:.2f} | Waist: {m["waist"]}")

print()
print(f"Total matches: {len(matches)}")
