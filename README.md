# Coddy - Daily Python Challenges

## 2026

### December

#### 30 - Curious Dog's Doghouse Adventure
Create a function named explore_doghouse that receives areas and energy as its parameters.

The function simulates a curious dog exploring an old, weathered doghouse in a backyard garden. The dog will explore each area of the doghouse, finding treats and toys, until it either runs out of energy, explores all areas, or finds a special treasure.

Here's how the exploration works. Areas are numbered from 1 to areas and visited in order. Before entering each area, the dog stops exploring if its energy is 0 or less.

If the area number is divisible by 3, the dog finds a treat and gains 2 energy points.
If the area number is divisible by 5, the dog finds a toy and loses 1 energy point.
If the area number is divisible by both 3 and 5, the dog finds a special treasure and immediately stops exploring. This check comes first, and the treasure also counts as an interesting item.
If the area number is not divisible by 3 or 5, the dog continues to the next area.
Use break and continue statements to control the flow of the exploration based on these conditions.

Parameters:

areas (int): The number of areas in the doghouse to explore.
energy (int): The dog's initial energy level.
The function returns an integer: the number of interesting items (treats, toys and the special treasure) the dog found during the exploration. For example, explore_doghouse(15, 10) returns 7 (areas 3, 5, 6, 9, 10, 12 and the treasure at 15).

#### 29 - Vintage Furniture Moving Labels
Write a function generate_moving_label that takes weight, fragility, room and returns a formatted moving label string.

The function analyzes vintage furniture items and creates detailed moving labels with handling instructions and priority codes.

Logic:
Determine weight category: light (≤20), medium (21-50), heavy (>50)
Calculate priority code: heavy+fragile=1, heavy+non-fragile=2, medium+fragile=3, medium+non-fragile=4, light+fragile=5, light+non-fragile=6
Add fragility warning for fragile items (fragility ≥ 7)
Format label with weight category, fragility status, room destination, and priority

Parameters:
weight (int): Item weight in pounds
fragility (int): Fragility score from 1-10 (10 = extremely fragile)
room (str): Destination room name
Returns: Formatted label string. Format: WEIGHT: [category] | FRAGILE: [YES/NO] | ROOM: [room] | PRIORITY: [code] [HANDLE WITH EXTREME CARE!] (only if fragile)
```
def generate_moving_label(weight, fragility, room):
    # Determine weight category
    if weight <= 20:
        weight_category = "LIGHT"
    elif weight <= 50:
        weight_category = "MEDIUM"
    else:
        weight_category = "HEAVY"
    
    # Determine if fragile
    is_fragile = fragility >= 7
    fragile_status = "YES" if is_fragile else "NO"
    
    # Calculate priority code
    if weight_category == "HEAVY":
        priority = 1 if is_fragile else 2
    elif weight_category == "MEDIUM":
        priority = 3 if is_fragile else 4
    else:  # LIGHT
        priority = 5 if is_fragile else 6
    
    # Format the label
    label = f"WEIGHT: {weight_category} | FRAGILE: {fragile_status} | ROOM: {room} | PRIORITY: {priority}"
    
    # Add fragility warning if fragile
    if is_fragile:
        label += "\nHANDLE WITH EXTREME CARE!"
    
    return label
```

#### 28 - Community Support Eligibility Checker
Write a function check_support_eligibility that takes income_status, contribution_history and returns a support eligibility message.

The function determines if a community member qualifies for support services by checking their income level and contribution history.

Conditions:

If income contains "low" AND contribution contains "yes": return "Eligible for full support"
If income contains "low" AND contribution contains "no": return "Eligible for basic support"
Otherwise: return "Not eligible for support"
Parameters:

income_status (str): Description of member's income level
contribution_history (str): Description of member's contribution record
Returns: Support eligibility message as a string. Format: "Eligible for full support", "Eligible for basic support", or "Not eligible for support"
```
def check_support_eligibility(income_status, contribution_history):
    if "low" in income_status and "yes" in contribution_history:
        return "Eligible for full support"
    elif "low" in income_status and "no" in contribution_history:
        return "Eligible for basic support"
    else:
        return "Not eligible for support"
```

#### 27 - Potluck Contribution Calculator
Create a function named potluck_contribution that receives dish_name and guest_count as parameters.

This function calculates the total number of servings for a dish at a potluck lunch based on the dish name and the number of guests bringing that dish.

The number of servings is determined by multiplying the number of characters in the dish name (spaces included) by the number of guests bringing the dish. If the last character of the dish name is a lowercase e, the number of servings is reduced by 1 per guest.

For example:

If the dish name is "Salad" and 3 guests are bringing it, the total servings would be 5 (characters in "Salad") * 3 (guests) = 15 servings.
If the dish name is "Cake" and 2 guests are bringing it, the total servings would be (4 (characters in "Cake") - 1 (because it ends with 'e')) * 2 (guests) = 6 servings.
If the dish name is "Fruit Salad" and 5 guests are bringing it, the total servings would be 11 (characters in "Fruit Salad", the space counts) * 5 (guests) = 55 servings.
Parameters:

dish_name (str): The name of the dish being brought to the potluck.
guest_count (int): The number of guests bringing the dish.
The function returns an integer representing the total number of servings for the given dish.
```
def potluck_contribution(dish_name, guest_count):
    servings_per_guest = len(dish_name)
    if dish_name.endswith('e'):
        servings_per_guest -= 1
    total_servings = servings_per_guest * guest_count
    return total_servings
```
#### 26 - Microorganism Classification
Create a function named classify_microorganism that receives shape and movement as its parameters.

Your task is to classify microscopic organisms based on their observed shape and movement pattern in a laboratory setting.

Use the following classification criteria:

If the shape is "round" and the movement is "stationary", classify as "Coccus bacteria"
If the shape is "rod" and the movement is "swimming", classify as "Bacillus bacteria"
If the shape is "spiral" and the movement is "corkscrew", classify as "Spirochete bacteria"
If the shape is "oval" and the movement is "gliding", classify as "Protozoa"
If the combination doesn't match any of these criteria, classify as "Unknown microorganism".

Parameters:

shape (str): The observed shape of the microorganism (e.g., "round", "rod", "spiral", "oval")
movement (str): The observed movement pattern of the microorganism (e.g., "stationary", "swimming", "corkscrew", "gliding")
The function returns a string representing the classification of the microorganism.
```
def classify_microorganism(shape, movement):
    if shape == "round" and movement == "stationary":
        return "Coccus bacteria"
    elif shape == "rod" and movement == "swimming":
        return "Bacillus bacteria"
    elif shape == "spiral" and movement == "corkscrew":
        return "Spirochete bacteria"
    elif shape == "oval" and movement == "gliding":
        return "Protozoa"
    else:
        return "Unknown microorganism"
```

#### 25 - Animal Name Match
Create a function named animal_match that receives animal_name and guess as its parameters.

This function aims to determine if the guessed animal name matches the actual animal name encountered in the forest.

Imagine you are playing a game in the forest where you try to guess the names of the animals you see. The function animal_match takes in two strings: animal_name representing the actual name of the animal, and guess representing your guess of the animal's name.

The function should compare the two strings and return True if your guess exactly matches the animal's name, considering case sensitivity. If your guess differs from the animal's name in any way, including case differences, the function should return False.

For example:

If animal_name is "Deer" and guess is "Deer", the function should return True since the guess matches the animal's name exactly.
If animal_name is "rabbit" and guess is "Rabbit", the function should return False because the case of the guess differs from the actual animal's name.
Your task is to implement the animal_match function to correctly compare the animal's name and the guess, and return the appropriate boolean value.

Parameters:

animal_name (str): The actual name of the animal encountered in the forest.
guess (str): Your guess of the animal's name.
The function returns a boolean value, either True if the guess matches the animal's name exactly, or False otherwise.
```
def animal_match(animal_name: str, guess: str) -> bool:
    return animal_name == guess
```

#### 24 - Garden Plot Watering Check
Write a function check_watering_needs that takes moisture_level, plant_type and returns a watering status message.

The function determines if a garden plot needs watering based on soil moisture and whether the plant is Hungarian grass or other plants.

Conditions:

Hungarian grass needs watering when moisture is below 30
Other plants need watering when moisture is below 50
Parameters:

moisture_level (int): Current soil moisture percentage (0-100)
plant_type (str): Type of plant ("hungarian_grass" or any other plant name)
Returns: Watering status message. Format: "Water needed" or "No watering needed"
```
def check_watering_needs(moisture_level, plant_type):
    if plant_type == "hungarian_grass":
        if moisture_level < 30:
            return "Water needed"
        else:
            return "No watering needed"
    else:
        if moisture_level < 50:
            return "Water needed"
        else:
            return "No watering needed"
```
#### 23 - Calculating Ideal Water Amount for Delicate Plants
Create a function named calculate_water_amount that receives plant_height and temperature as its parameters.

As a cautious gardener tending to delicate plants in your peaceful backyard, you need to calculate the ideal amount of water for each plant based on its height and the current temperature.

Follow these rules to calculate the water amount:

Base water amount: 50 ml per 10 cm of plant height
Temperature adjustment:
If temperature is below 20°C: reduce water by 10%
If temperature is above 30°C: increase water by 20%
For temperatures between 20°C and 30°C (inclusive): no adjustment
Minimum water amount: 10 ml
Maximum water amount: 200 ml
Round down the final result to the nearest whole number.

Parameters:

plant_height (float): The height of the plant in centimeters.
temperature (float): The current temperature in Celsius.
The function returns an integer representing the ideal amount of water in milliliters.
```
def calculate_water_amount(plant_height, temperature):
    # Calculate base water amount
    base_water = (plant_height / 10) * 50
    
    # Apply temperature adjustment
    if temperature < 20:
        water_amount = base_water * 0.9  # Reduce by 10%
    elif temperature > 30:
        water_amount = base_water * 1.2  # Increase by 20%
    else:
        water_amount = base_water  # No adjustment
    
    # Apply minimum and maximum limits
    water_amount = max(10, min(200, water_amount))
    
    # Round down to the nearest whole number
    return int(water_amount)

```

#### 22  - Family Reunion Discount Checker
Write a function check_reunion_discount that takes age and returns whether the family member qualifies for a special reunion discount.

A family member qualifies for the discount if their age is a perfect square number (like 1, 4, 9, 16, 25, etc.).

Parameters:

age (int): The family member's age
Returns: Boolean indicating if they qualify for the discount. Format: True or False
```
import math

def check_reunion_discount(age):
    sqrt_age = int(math.sqrt(age))
    return sqrt_age * sqrt_age == age
```

#### 21 - Free Shipping Rules
Complete shipping_fee(total, member). Return a shipping fee of 0 if the customer is a member or the order total is at least 50 coins. Otherwise return 5. Total is from 0 to 1000. Member is 1 for members and 0 otherwise.
```
def shipping_fee(total, member):
    if member == 1 or total >= 50:
        return 0
    return 5

```

#### 20 - Special Cleanup Crew Eligibility
Write a function check_volunteer_eligibility that takes volunteer_id, volunteer_name and returns a boolean indicating if the volunteer meets both eligibility criteria.

The function checks if a volunteer is eligible for the special cleanup crew by verifying their ID is a perfect square and their name contains "clean" (case-insensitive).

Conditions:

The volunteer ID must be a perfect square (like 1, 4, 9, 16, 25, etc.)
The volunteer name must contain "clean" in any case (Clean, CLEAN, clean, etc.)
Parameters:

volunteer_id (int): The volunteer's ID number
volunteer_name (str): The volunteer's name
Returns: Boolean value - True if both conditions are met, False otherwise. Format: True or False
```
import math

def check_volunteer_eligibility(volunteer_id, volunteer_name):
    # Check if volunteer_id is a perfect square
    sqrt_id = int(math.sqrt(volunteer_id))
    is_perfect_square = sqrt_id * sqrt_id == volunteer_id
    
    # Check if volunteer_name contains "clean" (case-insensitive)
    contains_clean = "clean" in volunteer_name.lower()
    
    # Return True only if both conditions are met
    return is_perfect_square and contains_clean
```

#### 19 - General Store Stock Status
Write a function stock_status that takes item_name, quantity and returns a stock status message for your general store.

The function checks inventory levels and returns appropriate status messages to help you manage your store's stock.

Conditions:

If quantity is 0: return "out of stock"
If quantity is 1-5: return "low in stock"
If quantity is 6 or more: return "in stock"

Parameters:

item_name (str): Name of the store item
quantity (int): Current stock quantity
Returns: Stock status message. Format: [item_name] is [status]

```
def stock_status(item_name, quantity):
    if quantity == 0:
        status = "out of stock"
    elif quantity >= 1 and quantity <= 5:
        status = "low in stock"
    else:
        status = "in stock"
    
    return f"{item_name} is {status}"
```

#### 17 - Range Training Recommendations
Write a function recommend_supplements that takes a member's skill level (string like "beginner", "intermediate", or "advanced") and their practice frequency (number of sessions per month), then returns a supplement recommendation as a string.

Return "safety course" if they're a beginner with fewer than 4 sessions per month, "advanced techniques" if they're advanced with 8 or more sessions, or "keep practicing" for everyone else.
```
def recommend_supplements(skill_level, practice_frequency):
    if skill_level == "beginner" and practice_frequency < 4:
        return "safety course"
    elif skill_level == "advanced" and practice_frequency >= 8:
        return "advanced techniques"
    else:
        return "keep practicing"
```

#### 15 - Factorial Last Nonzero Digit
Write lastFactorialDigit(n) to return the last nonzero decimal digit of the factorial of n. Remove trailing zeros before selecting the digit. The factorial of zero is one.

N is an integer from 0 to 1000. Remove factors of two and five from each multiplier, cancel their pairs, and track remaining factors modulo ten.

```
def lastFactorialDigit(n):
    twos=fives=0;result=1
    for value in range(1,n+1):
        while value%2==0: twos+=1;value//=2
        while value%5==0: fives+=1;value//=5
        result=result*value%10
    for _ in range(twos-fives): result=result*2%10
    return result

```
#### 14 - Cards Left After Dealing
Complete leftover_cards(cards, players). Deal as many full rounds as possible, giving one card to every player in each round. Return how many cards remain undealt. Cards is from 0 to 1000, and players is from 1 to 20.
```
def leftover_cards(cards, players):
    return cards % players
```

#### 13 - Premium Plant Label Formatter
Write a function format_premium_label that takes plant_id, plant_name and returns a formatted label string.

The function creates labels for premium plants only - plants with ID numbers that are perfect squares. For premium plants, format the label as shown below. For non-premium plants, return an empty string.

Parameters:
plant_id (int): The plant's identification number
plant_name (str): The name of the plant
Returns: Formatted label string for premium plants, empty string for others. Format: [ID] - NAME

#### 12 - Factorial Ending Zeros
Write factorialZeros(number). Return the number of consecutive zero digits at the end of the base-ten representation of the factorial of number. The factorial of zero is one, with no ending zeros.

Number is from 0 to 1000000000. Count factors of five without constructing the factorial. Multiples of twenty-five contribute an extra factor.
```
def leftover_cards(cards, players):
    return cards % players
```


#### 11 - Floor Quotient Sum
Write quotientSum(number). Return the sum of floor(number / d) for every integer d from one through number. Floor means rounding down.

Number is from 1 to 1000000. Group consecutive divisors with the same quotient to use O(sqrt(number)) groups instead of a full scan.
```
def quotientSum(number):
    total, left = 0, 1
    while left <= number:
        quotient = number // left
        right = number // quotient
        total += quotient * (right - left + 1)
        left = right + 1
    return total

```

#### 10 - Keep Volume in Range
Complete capped_volume(level, change). Apply change to the current volume level. Return 0 if the result is below zero, 100 if it exceeds one hundred, or the result itself otherwise. Level is from 0 to 100; change is from -200 to 200.
```
def capped_volume(level, change):
    result = level + change
    if result < 0:
        return 0
    if result > 100:
        return 100
    return result

```

#### 9 - Fiduciary Fund Calculator
Create a function named calculate_total_funds that receives account1, account2, account3, account4, and account5 as its parameters.

Shane, a fiduciary, needs to calculate the total amount of money he manages for his clients while applying some special rules based on the properties of the sum.

The function should perform the following steps:

Sum up all the account balances.
If the sum is a perfect square (like 9, 16, 25, etc.), add 100 to the total as a "square milestone" bonus.
If the sum is a prime number, subtract 50 from the total as a "prime number fee".
If the sum is divisible by 7, add 77 to the total as a "lucky seven bonus".
All three checks use the original sum (before any bonus or fee), and every rule that matches is applied. For example, a sum of 7 is prime and divisible by 7, so the result is 7 - 50 + 77 = 34.

Parameters:

account1 (int): Balance of the first client account.
account2 (int): Balance of the second client account.
account3 (int): Balance of the third client account.
account4 (int): Balance of the fourth client account.
account5 (int): Balance of the fifth client account.
The function returns an integer representing the final total after applying all the rules.

Note: A prime number is a number greater than 1 that has no positive divisors other than 1 and itself. A perfect square is an integer that is the square of another 

#### 8 - Alternate Plus and Minus
Complete alternating_steps(count). Add the integers from 1 through count, using a plus sign for odd integers and a minus sign for even integers. For count 4, return 1-2+3-4 = -2. Count is from 0 to 100; zero returns zero. Use a loop
```
def sigma(n):
    res = 0
    for i in range(1, n + 1):
        res += i
    return res
```

#### 7 - Prime Power In Factorial
Write factorialPower(number, prime). Return the largest exponent e for which prime raised to e divides the factorial of number. Prime is guaranteed to be prime. Return zero when prime exceeds number.

Number is from 0 to 1000000; prime is from 2 to 97. Count every multiple of prime, its square and its higher powers without constructing the factorial.
```
def factorialPower(number, prime):
    total = 0
    while number:
        number //= prime
        total += number
    return total
```

#### 6 - Vintage Farm Equipment Display Labels

Write a function create_equipment_label that takes equipment_name, start_number and returns a formatted display label string.

The function creates display labels for vintage farming equipment by incrementing the starting number and formatting it with proper spacing.

Parameters:
equipment_name (str): The name of the farming equipment
start_number (int): The starting display number
Returns: Formatted label string with equipment name and incremented number. Format: "equipment_name - incremented_number"

```
def create_equipment_label(equipment_name, start_number):
    incremented_number = start_number + 1
    return f"{equipment_name} - {incremented_number}"
```

#### 5 - Office Login String Generator
Create a function named generate_login_string that receives username and day_of_week as parameters.

This function generates a login string by combining the username and the current day of the week.

Parameters:

username (str): The employee's username.
day_of_week (str): The current day of the week (e.g., "Monday").
The function returns a string representing the generated login string.
```
def generate_login_string(username, day_of_week):
    return username + day_of_week
```

#### 4   Add the Decimal Digits
Complete digit_sum(number). Return the sum of the decimal digits of number. For 2045, return 11. Number is from 0 to 1000000. Use a loop that removes one digit at a time.
```
def digit_sum(number):
    remaining = number
    total = 0
    while remaining > 0:
        total += remaining % 10
        remaining = remaining // 10
    return total
```

#### 3 - Butterfly Observation Logger
Create a function named butterfly_logger that receives species_name, wing_color, body_length, and habitat as its parameters.

The function should combine these inputs to create a formatted log entry for a butterfly observed in a tropical research station.

The function should return a single string that includes all the information in a structured format.

Parameters:

species_name (str): The name of the butterfly species.
wing_color (str): The color of the butterfly's wings.
body_length (str): The length of the butterfly's body.
habitat (str): The habitat where the butterfly was observed.
The function returns a string containing the formatted log entry.

The log entry should have the following format:

"Butterfly Observation Log:
Species: [species_name]
Wing Color: [wing_color]
Body Length: [body_length]
Habitat: [habitat]
---"
Replace the placeholders in square brackets with the actual input values.

```def butterfly_logger(species_name, wing_color, body_length, habitat):
    log_entry = f"""Butterfly Observation Log:
Species: {species_name}
Wing Color: {wing_color}
Body Length: {body_length}
Habitat: {habitat}
---"""
    return log_entry
```

#### 2 - Crafting a Love Note
Create a function named craft_love_note that receives name1, name2, special_date, and term_of_endearment as parameters.

This function crafts a love note using the provided inputs. The note should be formatted as:

"Dearest [name1], Since [special_date], my heart has known only joy. You, my [term_of_endearment], are the light of my life. With every beat, I love you more, [name2]."

Parameters:
name1 (str): The name of the first person.
name2 (str): The name of the second person.
special_date (str): A significant date for the couple.
term_of_endearment (str): A loving nickname.
The function returns the formatted love note as a string.
```
def craft_love_note(name1, name2, special_date, term_of_endearment):
    love_note = f"Dearest {name1}, Since {special_date}, my heart has known only joy. You, my {term_of_endearment}, are the light of my life. With every beat, I love you more, {name2}."
    return love_note
```
#### 1 - Curious Scientist's Specimen Analyzer
Create a function named analyze_specimen that receives name and weight as its parameters.

The function should analyze a laboratory specimen and return a formatted string with the results.

Follow these steps to analyze the specimen:
Convert the specimen name to uppercase.
Calculate the "rarity score" by multiplying the length of the specimen's name by its weight.
Determine the specimen's category based on its weight:
If weight is less than 10 grams: "Micro"
If weight is between 10 and 100 grams (inclusive): "Small"
If weight is between 101 and 1000 grams (inclusive): "Medium"
If weight is greater than 1000 grams: "Large"
Return a formatted string that includes all this information.

Parameters:
name (str): The name of the specimen.
weight (int): The observed weight of the specimen in grams.
The function returns a string formatted as follows: "Specimen: [UPPERCASE_NAME], Weight: [WEIGHT]g, Category: [CATEGORY], Rarity Score: [RARITY_SCORE]"

```
def analyze_specimen(name, weight):
    uppercase_name = name.upper()
    rarity_score = len(name) * weight
    
    if weight < 10:
        category = "Micro"
    elif 10 <= weight <= 100:
        category = "Small"
    elif 101 <= weight <= 1000:
        category = "Medium"
    else:
        category = "Large"
    
    result = f"Specimen: {uppercase_name}, Weight: {weight}g, Category: {category}, Rarity Score: {rarity_score}"
    return result
```
### November

#### 30 - Fill Complete Crates
Complete full_crates(items, size). Each crate holds exactly size items. Return how many complete crates can be filled from items. Ignore any leftover items. Items is from 0 to 10000, and size is from 1 to 100.
```
def full_crates(items, size):
    return items // size
```


#### 29 - Americium Decay Simulation
Create a function named americium_decay that receives initial_atoms and days as its parameters.

The function simulates the decay of americium samples in a laboratory over time. Each day, int(remaining * 0.0005) atoms decay: take 0.05% of the atoms remaining at the start of that day, round that amount down to a whole number, and subtract it.

For example, with 10000 atoms, 5 atoms decay on day 1 (leaving 9995), and int(9995 * 0.0005) = 4 atoms decay on day 2.

Calculate the number of americium atoms remaining after the specified number of days using a loop.

Parameters:
initial_atoms (int): The initial number of americium atoms in the sample.
days (int): The number of days to simulate the decay.
The function returns an integer: the number of americium atoms remaining after the specified number of days.

```
def americium_decay(initial_atoms, days):
    remaining_atoms = initial_atoms
    decay_rate = 0.0005  # 0.05% decay per day
    
    for _ in range(days):
        decayed_atoms = int(remaining_atoms * decay_rate)
        remaining_atoms -= decayed_atoms
    
    return round(remaining_atoms)
```


#### 28 - Build a Greeting
Complete greeting_label(name). Return Hello, followed by name and then !. Include exactly one space after the comma. Name contains 1-30 English letters. For Ada, return Hello, Ada!.
```
def greeting_label(name):
    return 'Hello, ' + name + '!'
```

#### 27 - Concert Water Supply Tracker
Create a function named calculate_water_supplies that receives temperature and num_attendees as its parameters.

This function calculates the number of water bottles needed for attendees at a community concert in the park on a hot summer's day.

Rules:
Each attendee needs one bottle per FULL 10°C of temperature (temperature // 10, so 25.0 gives 2 and 39.9 gives 3), up to 40°C.
For temperatures above 40°C, assume a maximum of 4 bottles per attendee.
For temperatures below 10°C, assume a minimum of 1 bottle per attendee.
Every 10th attendee gets an extra bottle for wearing a funny hat (so num_attendees // 10 extra bottles in total).

Parameters:
temperature (float): The current temperature in Celsius at the park.
num_attendees (int): The number of people attending the concert.
The function returns an integer representing the total number of water bottles needed for the concert attendees.

```
def calculate_water_supplies(temperature, num_attendees):
    bottles_per_attendee = min(max(1, int(temperature) // 10), 4)
    total_bottles = bottles_per_attendee * num_attendees
    
    for i in range(1, num_attendees + 1):
        if i % 10 == 0:
            total_bottles += 1
    
    return total_bottles
```

#### 26 - Two Ticket Prices
```
def picnic_bill(adults, children):
    return adults * 12 + children * 7
```

#### 25 - Track Volunteer Hours for Health Campaign
Write a function track_volunteer_hours that takes initial_hours, additional_hours and returns the total volunteer hours.

The function calculates the updated total hours by adding the additional hours worked to the initial hour count.

Parameters:

initial_hours (int): Current volunteer hours logged
additional_hours (int): New hours worked during the health campaign
Returns: Total volunteer hours as an integer. Format: 25

def track_volunteer_hours(initial_hours, additional_hours):
    return initial_hours + additional_hours

#### 24 - Hours Into Minutes
Complete elapsed_minutes(hours, minutes). Return the total number of minutes represented by hours and minutes. Hours is from 0 to 23, and minutes is from 0 to 59. For 2 hours and 15 minutes, return 135.

```
def elapsed_minutes(hours, minutes):
    return hours * 60 + minutes
```

#### 23 - Calculate a Rectangle Boundary Length
Complete rectangle_boundary(width, height). Return the total length of the four sides of a rectangle. Width and height are integers from 1 to 1000, measured in the same units. For width 3 and height 5, return 16
```
def rectangle_boundary(width, height):
    return 2 * (width + height)
```

#### 22 - Baseball Equipment Inventory Update
Write a function update_inventory that takes equipment_name, current_count, change_amount and returns a formatted inventory string.

The function updates the equipment count by adding or subtracting the change amount, then returns the result in a specific format.

Parameters:
equipment_name (str): Name of the baseball equipment
current_count (int): Current number of items in inventory
change_amount (int): Amount to add (positive) or remove (negative)
Returns: Formatted string showing updated inventory. Format: Equipment: [name] - Count: [updated_count]

```
def update_inventory(equipment_name, current_count, change_amount):
    updated_count = current_count + change_amount
    return f"Equipment: {equipment_name} - Count: {updated_count}"
```

#### 21 - Increasing Weekly Deposits
Complete saved_after_weeks(start, deposit, weeks). Start with start coins. Deposit deposit coins in week one, one more coin in week two, and continue increasing each deposit by one. Return the balance after weeks weeks. Start and deposit are from 0 to 1000; weeks is from 0 to 100. Use a loop.

```
def saved_after_weeks(start, deposit, weeks):
    balance = start
    current = deposit
    week = 0
    while week < weeks:
        balance += current
        current += 1
        week += 1
    return balance

```

#### 20 - Sum a Stepped Countdown
Complete countdown_total(start, step). Add start, then repeatedly subtract step and add the next value while it is positive. Return the sum. For start 10 and step 3, return 10+7+4+1 = 22. Start is from 0 to 1000; step is from 1 to 100.

```
def countdown_total(start, step):
    value = start
    total = 0
    while value > 0:
        total += value
        value -= step
    return total
```

#### 19 - Change From a Purchase
Complete purchase_change(paid, price, quantity). Return the change after buying quantity items at price coins each and paying paid coins. Price and quantity are each from 0 to 100. Paid is from the total cost through 20000. No tax is added.

```
def purchase_change(paid, price, quantity):
    return paid - price * quantity
```

#### 18 - Sleepy Morning Swim Simulator
Create a function named morning_swim that receives laps and energy_level as its parameters.

The function simulates a sleepy morning swim in the lake, taking into account the swimmer's energy level and the number of laps they plan to swim.

The function should use a loop to go through each lap, implementing different behaviors based on the swimmer's energy level. It should then return a formatted string describing the swim session.

Parameters:
laps (int): The number of laps the swimmer plans to do. This should be a positive integer.
energy_level (str): The swimmer's energy level. This should be one of three strings: "high", "medium", or "low".
Go through the planned laps numbered 1 to laps and apply these rules based on the energy level:
"high": the swimmer completes every lap and takes no breaks.
"medium": the swimmer completes every lap and takes a break after every lap whose number is a multiple of 3 (laps 3, 6, 9, ...).
"low": on every lap whose number is a multiple of 4, the swimmer takes a break. The swimmer then skips every even-numbered lap (use continue), so only odd-numbered laps are completed. A break on a skipped lap still counts.
Return a string in exactly this format:

Laps completed: {completed}, Breaks taken: {breaks}. {comment}

where the comment depends on the energy level:

"high": Great job! You completed all laps without breaks.
"medium": Nice work! You took some breaks but still finished strong.
"low": Well done! You managed to swim despite low energy.
For example, morning_swim(8, "low") returns Laps completed: 4, Breaks taken: 2. Well done! You managed to swim despite low energy.

#### 17 - Choose an Age Band
Complete entry_price(age). Return an admission price in coins: ages below 5 pay 0; ages 5-17 pay 8; ages 18-64 pay 12; ages 65 and above pay 6. Age is from 0 to 120.

```
def entry_price(age):
    if age < 5:
        return 0
    if age < 18:
        return 8
    if age < 65:
        return 12
    return 6
```

#### 16 - Market Booth Analysis
Create a program that helps a market vendor analyze three pieces of information about their booth and business.

Input:

First line: an integer representing the booth number
Second line: two integers separated by a space, representing temperature readings from two market sections
Third line: an integer representing the year the vendor started their business
Output:

First line: valid if the booth number is a triangular number (1, 3, 6, 10, 15, ...), otherwise invalid
Second line: the temperature reading with the larger absolute value (if both have equal absolute values, print the greater numeric value)
Third line: modern if the year is in the 21st century (2001-2100), otherwise traditional
Note: A triangular number is a number that can be represented as n × (n + 1) / 2 for some positive integer n.
```
# Read inputs
booth_number = int(input())
temp_line = input().split()
temp1 = int(temp_line[0])
temp2 = int(temp_line[1])
year = int(input())

# Check if booth number is triangular
# A triangular number satisfies: n * (n + 1) / 2 = booth_number
# So: n^2 + n - 2*booth_number = 0
# Using quadratic formula: n = (-1 + sqrt(1 + 8*booth_number)) / 2
# n must be a positive integer
is_triangular = False
n = 1
while n * (n + 1) // 2 <= booth_number:
    if n * (n + 1) // 2 == booth_number:
        is_triangular = True
        break
    n += 1

if is_triangular:
    print("valid")
else:
    print("invalid")

# Find temperature with larger absolute value
abs1 = abs(temp1)
abs2 = abs(temp2)

if abs1 > abs2:
    print(temp1)
elif abs2 > abs1:
    print(temp2)
else:
    # Equal absolute values, print the greater numeric value
    print(max(temp1, temp2))

# Check if year is in 21st century (2001-2100)
if 2001 <= year <= 2100:
    print("modern")
else:
    print("traditional")
```

#### 15 - Read Values Until the Stop Marker
Read integers one per line until a value of 0 appears. Print the sum of the preceding values. The stop marker is not part of the sum. There are 0-20 values before it, each from -100 to 100 and nonzero. Input ends with the stop marker. If it is the first value, print 0.
```
value = int(input())
total = 0
while value != 0:
    total += value
    value = int(input())
print(total)
```

#### 14 - Total Every Integer in an Inclusive Range
Read the first and last integers of a range on separate lines. Print the sum of every integer in that range, including both endpoints. Both bounds are from -100 to 100, and the first does not exceed the last. For first 2 and last 4, print 9.

End each output line with a newline. Print only the requested output, with no input prompts.
```
first = int(input())
last = int(input())
total = 0
i = first
while i <= last:
    total += i
    i += 1
print(total)
```

#### 13 - Count the Multiples of Three
Read two whole numbers a and b on separate lines, with a not greater than b. Both are from -100 to 100.

Count how many numbers from a to b, including both ends, are divisible by 3, and print Count: followed by that number.
```
a = int(input())
b = int(input())

count = 0
for number in range(a, b + 1):
    if number % 3 == 0:
        count += 1
print(f"Count: {count}")
```
#### 12 - List Every Row and Seat
Read a row count and a seats-per-row count on separate lines. Number both rows and seats starting at 1. Print every pair as row seat, with one space between the numbers and one pair per line. Complete each row in increasing seat order before moving to the next row. Both counts are from 1 to 5.

End each output line with a newline. Print only the requested output, with no input prompts.

```
rows = int(input())
seats = int(input())
row = 1
while row <= rows:
    seat = 1
    while seat <= seats:
        print(row, seat)
        seat += 1
    row += 1
```

#### 11 - Count Positive Values in a Sized Input
Read a count n, then read exactly n integers, one per line. Print how many of those integers are strictly positive. Zero does not count. The count is from 0 to 20; each following value is from -100 to 100. When the count is zero, print 0.

End each output line with a newline. Print only the requested output, with no input prompts.
```
n = int(input())
positive = 0
i = 0
while i < n:
    value = int(input())
    if value > 0:
        positive += 1
    i += 1
print(positive)
```

#### 10 - Print a Times Table Row
Read a whole number n from 1 to 12. Print its times table from 1 to 10, one line each, in the form n x i = result.
```
n = int(input())

for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
```

#### 9 - Print a Numbered Multiplication Table
Read a number and a row count on separate lines. For each multiplier from 1 through the row count, print number x multiplier = product, with one space between each part. Use the lowercase letter x. The number is from 0 to 20; the row count is from 1 to 12.

End each output line with a newline. Print only the requested output, with no input prompts.
```
number = int(input())
rows = int(input())
i = 1
while i <= rows:
    print(number, "x", i, "=", number * i)
    i += 1
```



#### 8  - Count the Collatz Steps
Start from a whole number n from 1 to 10000. While it is not 1, replace it: an even number is halved, and an odd number becomes three times itself plus one.
```
n = int(input())

steps = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps += 1
print(f"Steps: {steps}")
```



#### 7 - Count Down to Liftoff
Read a whole number n from 1 to 20. Print the numbers from n down to 1, one per line, then print Liftoff!.

```
n = int(input())

for i in range(n, 0, -1):
    print(i)
print("Liftoff!")
```

#### 6 - Add Up the Even Numbers
Read a whole number n from 0 to 1000. Add up every even number from 2 to n (including n when it is even) and print Sum: followed by the total.

For 7, the even numbers are 2, 4 and 6:

Sum: 12
```
n = int(input())

total = 0
for i in range(2, n + 1, 2):
    total += i
print(f"Sum: {total}")

```

#### 5 - Weeks to Reach a Savings Goal
A savings account starts at 0, and every week you add the same deposit. Read the goal on the first line and the weekly deposit on the second. Both are whole numbers: the goal is from 1 to 200 and the deposit from 1 to 50.

After each week, print the balance as Week N: B, where N counts weeks from 1. Stop after the first week in which the balance reaches or passes the goal, then print Weeks: N with the number of weeks it took.

For a goal of 10 and a deposit of 4, print:

Week 1: 4
Week 2: 8
Week 3: 12
Weeks: 3

```
goal = int(input())
deposit = int(input())
balance = 0
week = 0
while balance < goal:
    week += 1
    balance += deposit
    print(f"Week {week}: {balance}")
print(f"Weeks: {week}")

```

#### 4 - Community Garden Budget Calculator
Write a function calculate_garden_budget that takes soil_cost, seeds_cost, and tools_cost and returns the total cost needed for setting up a community garden plot.

Arthur, the mustachioed volunteer coordinator, needs to calculate the total budget required for each new garden plot including soil preparation, fiddleneck seeds, and basic gardening tools.

Parameters:

soil_cost (float): Cost of soil preparation
seeds_cost (float): Cost of seeds and plants
tools_cost (float): Cost of basic gardening tools
Returns: the total cost as a float rounded to 2 decimal places with round(total, 2). For example, 12.99, 8.49 and 19.99 return 41.47, and 45.5, 25.75 and 54.25 return 125.5.
```
def calculate_garden_budget(soil_cost, seeds_cost, tools_cost):
    return round(soil_cost + seeds_cost + tools_cost, 2)

```

#### 3 - Market Price Calculator
Create a function named marketPriceCalculator that receives product_code, price_per_unit, and quantity as its parameters.

This function calculates the total price of a product based on its unique code and pricing strategies:

If 'X7' is in product_code, apply a 7% discount to price_per_unit.
If 'A1B' is in product_code, increase price_per_unit by 5%.
For each 'C' in product_code, reduce price_per_unit by 2% cumulatively.
After applying these adjustments, calculate the total_price by multiplying the adjusted price_per_unit by the quantity.

Parameters:

product_code (str): Unique identifier for each product.
price_per_unit (float): Base price per unit of the product.
quantity (int): Number of units purchased.
The function returns the total price as a float rounded to 2 decimal places with round(total_price, 2), for example 705.89 or 93.0.

```
def marketPriceCalculator(product_code, price_per_unit, quantity):
    if 'X7' in product_code:
        price_per_unit *= 0.93
    if 'A1B' in product_code:
        price_per_unit *= 1.05
    c_count = product_code.count('C')
    if c_count > 0:
        price_per_unit *= (1 - 0.02) ** c_count
    total_price = price_per_unit * quantity
    return round(total_price, 2)

```

#### 2 - Calculate Average Lava Temperature
Create a function named calculate_lava_temp_avg that receives temp1, temp2, and temp3 as its parameters.

As a scientist conducting experiments in a geological research station near an active volcano, you need to calculate the average temperature of lava samples. Your function should compute the average of three temperature readings from lava samples.

Parameters:

temp1 (float): The first temperature reading in Celsius.
temp2 (float): The second temperature reading in Celsius.
temp3 (float): The third temperature reading in Celsius.
The function returns a float representing the average temperature of the three readings.

Remember to use basic arithmetic operations (addition and division) to calculate the average. The result should be a float value.


```
def calculate_lava_temp_avg(temp1, temp2, temp3):
    return (temp1 + temp2 + temp3) / 3
```

#### 1 - Diner Order Processing
Write a function process_order that takes stock_count, price, payment and returns the order status and change amount.

The function checks if there's enough stock and sufficient payment, then calculates the change or shortage.

Conditions:

Check stock first: if stock_count <= 0, return Rejected, out of stock (no amount).
Otherwise, if payment < price, the order is rejected: calculate the shortage (price - payment).
Otherwise the order is accepted: calculate the change (payment - price).
Parameters:

stock_count (int): Number of items available
price (float): Cost of the menu item
payment (float): Amount customer paid
Returns: Order status and amount. Format: "Accepted, change: $2.50" or "Rejected, shortage: $1.25" or "Rejected, out of stock". Always show the amount with exactly two decimal places, for example $0.00 or $50.00.
```
def process_order(stock_count, price, payment):
    if stock_count <= 0:
        return "Rejected, out of stock"
    elif payment < price:
        shortage = price - payment
        return f"Rejected, shortage: ${shortage:.2f}"
    else:
        change = payment - price
        return f"Accepted, change: ${change:.2f}"
```

### October

#### 31 - Total Scores Until a Zero
Scores arrive one per line. A 0 marks the end and is not a score. Read the lines until the 0, then print how many scores there were and their total.

For the lines 5, 12, 3 and 0:

Count: 3
Total: 20
Every score is a whole number from 1 to 100, and there are at most 50 of them.

```
count = 0
total = 0
score = int(input())
while score != 0:
    count += 1
    total += score
    score = int(input())
print(f"Count: {count}")
print(f"Total: {total}")

```

#### 30 - Rare Book Catalog Entry
Write a function create_catalog_entry that takes title, year, value and returns a formatted catalog entry string.

The function creates a standardized library catalog entry by combining the book information with calculated handling fee.

Parameters:

title (str): The book's title
year (int): Publication year
value (int): Estimated value in dollars
The handling fee is 5% of the value, rounded down to whole dollars. For example, a value of 25 gives a fee of 1 and a value of 10 gives 0.

Returns: Formatted catalog entry string. Format: Title: [title] | Year: [year] | Value: $[value] | Fee: $[fee]

```
def create_catalog_entry(title, year, value):
    fee = value * 5 // 100
    return f"Title: {title} | Year: {year} | Value: ${value} | Fee: ${fee}"

```

#### 29 - Planning the Herb Garden Plot
Write a function plan_herb_garden that takes plot_size (float), volunteers (int), and include_rare (bool) and returns a formatted string about the garden allocation.

The function calculates how much space each volunteer gets by dividing the total plot size by the number of volunteers, then formats this information along with whether rare herbs (like knotted marjoram) will be included.

Parameters:

plot_size (float): Total garden area in square meters
volunteers (int): Number of people helping with the garden
include_rare (bool): Whether to plant rare herbs
Returns: A formatted string showing space per volunteer and rare herb status. Format: Each volunteer gets X square meters. Rare herbs: Yes/No

#### 28 - Gorgonin Counter
Complete the code to print 'Gorgonin' when the count is greater than 3.
```
count = 0
while count < 5:
    count += 1
    if count > 3:
        print('Gorgonin')
```

#### 27 - Seats for Every Passenger
Read a passenger count and a seats-per-vehicle count on separate lines. Print the smallest number of vehicles that can seat everyone. A partly filled vehicle still counts. With zero passengers, print 0. Passengers is from 0 to 10000; seats is from 1 to 100.

End each output line with a newline. Print only the requested output, with no input prompts.
```
passengers = int(input())
seats = int(input())
print((passengers + seats - 1) // seats)

```

#### 26 - Apprentice's Weekly Assessment
Create a program that helps you manage your apothecary apprentice duties. You'll receive three ingredient measurements (in drams) and a performance score, each as a whole number on its own line.

First, check if the three measurements form a geometric progression, where each value equals the previous one multiplied by the same ratio. A sequence whose first measurement is 0 is not geometric. Print Geometric or Not geometric.

Then calculate your weekly bonus: start with 10.0 silver coins, multiply by 1.5 if your performance is from 80 to 89, or multiply by 2.0 if it is from 90 to 100. Any other score keeps the bonus at 10.0. Print the bonus with one decimal place, for example 15.0.

```
# Read the three ingredient measurements and performance score
a = int(input())
b = int(input())
c = int(input())
performance = int(input())

# Check if the measurements form a geometric progression
# In a geometric progression: b/a = c/b (the ratio is constant)
# To avoid division issues, we can check: b * b = a * c
if a != 0 and b * b == a * c:
    print("Geometric")
else:
    print("Not geometric")

# Calculate weekly bonus
bonus = 10.0
if 80 <= performance <= 89:
    bonus *= 1.5
elif 90 <= performance <= 100:
    bonus *= 2.0

print(f"{bonus:.1f}")

```

#### 25 - Turn a Row and Seat Into a Ticket Number
Read the number of seats per row, a row number and a seat number on separate lines. Ticket numbers start at 1, increase across each row, then continue on the next row. Print the ticket number using (row - 1) * seatsPerRow + seat. Seats per row and row number are from 1 to 100; the seat number is from 1 through the seats-per-row count. For inputs 4, 2 and 3, print 7.

End each output line with a newline. Print only the requested output, with no input prompts.
```
width = int(input())
row = int(input())
seat = int(input())
print((row - 1) * width + seat)

```

#### 24 - Round a Whole Number to the Nearest Ten

Read an integer from 0 to 10000. Print the nearest multiple of ten. If it is exactly halfway between two multiples, choose the larger one. For 25, print 30.

End each output line with a newline. Print only the requested output, with no input prompts.

```
n = int(input())
print(((n + 5) // 10) * 10)

```

#### 23 - Round a Whole Number to the Nearest Ten

Read an integer from 0 to 10000. Print the nearest multiple of ten. If it is exactly halfway between two multiples, choose the larger one. For 25, print 30.

End each output line with a newline. Print only the requested output, with no input prompts.

```
n = int(input())
print(((n + 5) // 10) * 10)
```

#### 22 - Garden Plot Assignment
Create a program that reads a garden plot name and number, then formats the name properly and determines if the plot gets extra sun exposure.

First, capitalize the first letter of each word in the plot name. Then check if the plot number is a "sunny number" - a number where adding 1 gives a perfect square (like 8, because 8+1=9=3²). Print the formatted name, then "Sunny plot" if it's sunny, or "Shaded plot" otherwise.

```
# Read the plot name and number
plot_name = input()
plot_number = int(input())

# Capitalize the first letter of each word
formatted_name = plot_name.title()

# Check if the plot number is a "sunny number"
# A sunny number is one where adding 1 gives a perfect square
next_number = plot_number + 1

# Check if next_number is a perfect square
# We can do this by taking the square root and checking if it's an integer
import math
sqrt_value = math.sqrt(next_number)
is_sunny = sqrt_value == int(sqrt_value)

# Print the formatted name
print(formatted_name)

# Print whether it's sunny or shaded
if is_sunny:
    print("Sunny plot")
else:
    print("Shaded plot")
```

#### 21 - Exactly One of Three Switches Is On
Read three switch states on separate lines. Each is 0 for off or 1 for on. Print ONE if exactly one switch is on; otherwise print OTHER.

End each output line with a newline. Print only the requested output, with no input prompts.
```
a = int(input())
b = int(input())
c = int(input())
if a + b + c == 1:
    print("ONE")
else:
    print("OTHER")
```

#### 20 - Break Seconds Into Three Clock Units
Read a nonnegative duration in seconds, from 0 to 86399. Print three integers on one line, separated by single spaces: complete hours, remaining complete minutes, remaining seconds. Do not pad the numbers with zeroes. For 3661, print 1 1 1.

End each output line with a newline. Print only the requested output, with no input prompts.

```
seconds = int(input())
hours = seconds // 3600
minutes = (seconds % 3600) // 60
remaining = seconds % 60
print(hours, minutes, remaining)

```

#### 19 - Work Out a Parking Fee
A car park charges by the number of whole hours parked: up to 1 hour is free, up to 3 hours costs 4, up to 8 hours costs 9, and anything longer costs 15. Members pay half of any fee, rounded down.

Read the hours parked and whether the driver is a member (true or false). Print Fee: followed by the amount. For 5 and true:

Fee: 4

```
hours = int(input())
is_member = input() == "true"

if hours <= 1:
    fee = 0
elif hours <= 3:
    fee = 4
elif hours <= 8:
    fee = 9
else:
    fee = 15
if is_member:
    fee = fee // 2
print(f"Fee: {fee}")

```

#### 18 - Swap Two Seat Numbers
Two friends booked seats, and they want to trade. Read the first friend's seat on the first line and the second friend's seat on the second line.

Swap the values so that first_seat holds the second friend's old seat and second_seat holds the first friend's old seat. Use a third variable to keep one value while you move the other. Then print:

first_seat = 14C
second_seat = 2A
That example is for the input 2A and 14C.

```
first_seat = input()
second_seat = input()

temp = first_seat
first_seat = second_seat
second_seat = temp

print(f"first_seat = {first_seat}")
print(f"second_seat = {second_seat}")

```

#### 17 - Print a Welcome Home Banner
A family hangs a banner on the door for someone coming home from a long trip. Read that person's name on one line.

Print a banner of four lines: a row of ten equals signs ==========, then WELCOME HOME, then the name, then the same row of equals signs again.

For Mia:

==========
WELCOME HOME
Mia
==========

```
name = input()

print("==========")
print("WELCOME HOME")
print(name)
print("==========")

```

#### 16 - Apply a Discount in Whole Coins
Read a price and a discount percentage on separate lines. First compute the discount in whole coins by rounding price * percentage / 100 down. Subtract that whole-coin discount from the original price and print the result. Price is from 0 to 10000, and percentage is from 0 to 100. For price 19 and percentage 10, the discount is 1 coin and the result is 18.

End each output line with a newline. Print only the requested output, with no input prompts.

```
price = int(input())
percentage = int(input())
discount = (price * percentage) // 100
print(price - discount)

```

#### 15 - Reschedule a Dentist Appointment
A dentist's office moves an appointment and keeps a note of the old time. Read the current appointment on the first line and the new one on the second line.

Save the current appointment in a new variable named old_day, then change day to the new appointment. The starter code already prints both variables, in the form Appointment: DAY and Moved from: OLD_DAY.

For Tuesday 10:00 and Friday 15:30:

Appointment: Friday 15:30
Moved from: Tuesday 10:00

```
day = input()
new_day = input()

old_day = day
day = new_day

print(f"Appointment: {day}")
print(f"Moved from: {old_day}")

```

#### 14 - Even or Odd for Signed Input
Read an integer from -10000 to 10000. Print EVEN if it is divisible by two, including zero. Otherwise print ODD. Negative odd numbers must also print ODD.

End each output line with a newline. Print only the requested output, with no input prompts.

```
n = int(input())
if n % 2 == 0:
    print("EVEN")
else:
    print("ODD")
```

#### 13 - Print the Places of a Three-Digit Number
Read an integer from 100 to 999. Print its hundreds, tens and units digits on one line separated by single spaces, in that order. Include zero digits. For 407, print 4 0 7.

End each output line with a newline. Print only the requested output, with no input prompts.
```
n = int(input())
print(n // 100, (n // 10) % 10, n % 10)
```

#### 12 - Count Characters on an Input Line
Read one line and print its character count as an integer. Count internal spaces too; do not count the line ending. The input has 1-60 ASCII letters, digits or spaces and no leading or trailing space. For A B, print 3.

End each output line with a newline. Print only the requested output, with no input prompts.
```s = input()
print(len(s))
```

#### 11 - Add Numbers From Three Input Lines
Read three integers, each on its own line, and print their sum on one line. Each integer is between -1000 and 1000. Read the input as numbers before adding.

End each output line with a newline. Print only the requested output, with no input prompts.
```a = int(input())
b = int(input())
c = int(input())
print(a + b + c)
```

#### 10 - Print
Read one line of text. Print it between [ and ], with exactly one added space after the opening bracket and before the closing bracket. Preserve every character of the input. The line has 1-60 ASCII letters, digits or spaces, with no leading or trailing space. For input Green tea, print [ Green tea ].

End each output line with a newline. Print only the requested output, with no input prompts.
```s = input()
print("[", s, "]")
```
#### 9 - Light Up a Theater Marquee
A theater puts tonight's show on the sign above its door. Read the play, the lead actor, the second actor and the curtain time, each on its own line.

Print eight lines: TONIGHT ONLY, the play, starring, the lead actor, and, the second actor, Curtain at and the time.

For Hamlet, Ada Stone, Leo Park and 19:30:
TONIGHT ONLY
Hamlet
starring
Ada Stone
and
Leo Park
Curtain at
19:30

```
play = input()
lead = input()
second = input()
time = input()

print("TONIGHT ONLY")
print(play)
print("starring")
print(lead)
print("and")
print(second)
print("Curtain at")
print(time)

```

#### 8 - Choose a Thermostat Mode
Read the room temperature on the first line and the target temperature on the second, both whole degrees.

Print Mode: Heat when the room is more than 1 degree below the target, Mode: Cool when it is more than 1 degree above it, and Mode: Hold otherwise.

For 18 and 21:

Mode: Heat

```room = int(input())
target = int(input())

if room < target - 1:
    print("Mode: Heat")
elif room > target + 1:
    print("Mode: Cool")
else:
    print("Mode: Hold")
```

#### 7 - Announce a Song on the Radio

A radio host reads the song details from a card. Read the song title, the artist and the title of the next song, each on its own line.

Print six lines: Now playing:, the song title, by, the artist, Coming up next: and the next song's title.

For Yellow Submarine, The Beatles and Here Comes the Sun:

Now playing:
Yellow Submarine
by
The Beatles
Coming up next:
Here Comes the Sun

```
song = input()
artist = input()
next_song = input()

print("Now playing:")
print(song)
print("by")
print(artist)
print("Coming up next:")
print(next_song)

```

#### 6 - Print a Wedding Table Card
Each wedding guest gets a card at their seat. Read the table number on the first line and the guest's name on the second line.

The card shows the name before the table number. Print four lines: Welcome to our wedding, the guest's name, Your table is, and the table number.

For the input 7 and Ada Lovelace:

Welcome to our wedding
Ada Lovelace
Your table is
7


```
table = input()
guest = input()

print("Welcome to our wedding")
print(guest)
print("Your table is")
print(table)
```
#### 5 - Check a Parcel Against the Weight Limit
A courier accepts parcels up to a weight limit. Read the parcel weight on the first line and the limit on the second, both whole kilograms.

Print three lines: whether the parcel is over the limit, whether it is exactly at the limit, and how many kilograms are left before the limit (negative when it is over).

For a weight of 12 and a limit of 20:
Over limit: False
Exactly at limit: False
Kilograms left: 8
Print only these lines, with no input prompts.

```
weight = int(input())
limit = int(input())

over = weight > limit
exact = weight == limit
left = limit - weight

print(f"Over limit: {over}")
print(f"Exactly at limit: {exact}")
print(f"Kilograms left: {left}")
```

#### 4 - Decide on Free Shipping
A shop ships for free when the order total is at least 50, or when the customer is a member and the order is not a bulky item.

Read the order total (a whole number), whether the customer is a member and whether the item is bulky (true or false), each on its own line. 
Print Free shipping: followed by True or False.
For 30, true and false:
Free shipping: True
Print only these lines, with no input prompts.

```
total = int(input())
is_member = input() == "true"
is_bulky = input() == "true"

free = total >= 50 or (is_member and not is_bulky)
print(f"Free shipping: {free}")
```
#### 3 - Fill In a Conference Badge
Read a first name, a last name and a role, each on its own line. Store the full badge text in a variable named badge in the form ROLE: FIRST LAST, and set a variable printed to True.

Then print both variables. For the input Ada, Lovelace and Speaker:
badge = Speaker: Ada Lovelace
printed = True
Print only these lines, with no input prompts.
```
first = input()
last = input()
role = input()

badge = f"{role}: {first} {last}"
printed = True

print(f"badge = {badge}")
print(f"printed = {printed}")

```

#### 2 - Can the Roller Coaster Start
A rider may board when they are at least 120 cm tall and at least 8 years old, or when they are at least 110 cm tall and riding with an adult.

Read the height, the age, and whether an adult rides along (true or false), each on its own line. Print Can ride: followed by True or False.

For 115, 7 and true:

Can ride: True
Print only these lines, with no input prompts.

```
height = int(input())
age = int(input())
with_adult = input() == "true"

can_ride = (height >= 120 and age >= 8) or (height >= 110 and with_adult)
print(f"Can ride: {can_ride}")
```

#### 1 - Sleep In on the Weekend
Days are numbered from 1 (Monday) to 7 (Sunday). You sleep in when the day is 6 or 7 and no alarm is set.

Read the day number and whether an alarm is set (true or false). Print whether it is the weekend, then whether you sleep in. For 6 and true:

Weekend: True
Sleep in: False
Print only these lines, with no input prompts.

```
day = int(input())
alarm = input() == "true"

weekend = day >= 6
sleep_in = weekend and not alarm
print(f"Weekend: {weekend}")
print(f"Sleep in: {sleep_in}")

```

### September

#### 30 - Vaccine Eligibility Checker
Create a function named vaccine_eligibility that receives age, has_allergies, and previous_reactions as its parameters.

The function should determine whether a patient is eligible for a vaccine based on their age and medical history. This challenge simulates a scenario where a nurse at a local clinic needs to assess patient eligibility for vaccination.

Use conditional statements and logical operators to implement the following eligibility criteria:
Patients under 12 years old are not eligible for the vaccine.
Patients 12 years and older are eligible, but with different recommendations based on their medical history:
If they have allergies or previous adverse reactions to vaccines, they should consult with a doctor first.
If they have no allergies and no previous reactions, they can proceed with the vaccine.

Parameters:
age (int): The patient's age in years.
has_allergies (bool): Whether the patient has any known allergies (True if they have allergies, False otherwise).
previous_reactions (bool): Whether the patient has had previous adverse reactions to vaccines (True if they have had reactions, False otherwise).
The function should return a string indicating whether the patient is eligible for the vaccine and any precautions or recommendations.

Ensure your implementation uses if-else statements and logical operators efficiently to determine the appropriate output based on the input conditions.



#### 29 - Library Access Control System
Write a function process_library_access that takes member_level, current_checkouts, book_available and returns a boolean indicating checkout approval.

The function processes library member access by incrementing checkout counters based on membership type and validating multiple conditions for book checkout eligibility.

Logic:
Increment current_checkouts by 1 if member_level is "premium" or by 2 if "standard"
Check if updated checkout count doesn't exceed limits: premium (10 books), standard (5 books), basic (3 books)
Approve checkout only if book is available AND checkout limit not exceeded

Conditions:
Premium members: increment by 1, limit 10 books
Standard members: increment by 2, limit 5 books
Basic members: no increment, limit 3 books
Book must be available for any approval

Parameters:
member_level (str): Member type ("premium", "standard", or "basic")
current_checkouts (int): Current number of books checked out
book_available (bool): Whether the requested book is available
Returns: Boolean indicating if checkout is approved. Format: True or False

#### 28 - Family Reunion RSVP Checker
Write a function check_reunion_attendance that takes name, is_available, rsvp_confirmed and returns a personalized message string.

The function checks if a family member can attend the reunion on the 28th and creates an appropriate message based on their availability and RSVP status.

Conditions:
If both available AND RSVP confirmed: return confirmation message
If not available OR RSVP not confirmed: return regret message

Parameters:
name (str): Family member's name
is_available (bool): Whether they're available on the 28th
rsvp_confirmed (bool): Whether they confirmed their RSVP
Returns: Personalized message string. Format: "Hi [name], we're excited to see you at the family reunion on the 28th!" or "Hi [name], we're sorry you can't make it to the family reunion on the 28th."

```
def check_reunion_attendance(name, is_available, rsvp_confirmed):
    if is_available and rsvp_confirmed:
        return f"Hi {name}, we're excited to see you at the family reunion on the 28th!"
    else:
        return f"Hi {name}, we're sorry you can't make it to the family reunion on the 28th."
```

#### 27 - Check Three Readings in Order

```
a = int(input())
b = int(input())
c = int(input())
if a <= b and b <= c:
    print("ORDERED")
else:
    print("UNORDERED")

```

#### 26 - Repeat an Input Message on Separate Line
Read a count on the first line and a message on the second. Print the message on exactly that many output lines. The count is from 1 to 20. The message contains 1-60 ASCII letters, digits or spaces, without leading or trailing space. Preserve the message exactly.

End each output line with a newline. Print only the requested output, with no input prompts.
```
count = int(input())
message = input()
i = 0
while i < count:
    print(message)
    i += 1
```

#### 25 - Detect a Value Outside a Window
Read a value, a lower limit and an upper limit on separate lines. Print OUTSIDE if the value is below the lower limit or above the upper limit. Otherwise print INSIDE. The endpoints are inside. All inputs are from -1000 to 1000, and the lower limit does not exceed the upper limit.

End each output line with a newline. Print only the requested output, with no input prompts.
```
value = int(input())
lower = int(input())
upper = int(input())
if value < lower or value > upper:
    print("OUTSIDE")
else:
    print("INSIDE")
```

#### 24 - Pirate Captain's Hull Repair
Create a function named repair_pirate_ship that receives wood_planks, nails, and damage_size as its parameters.

The function should determine if the pirate captain has enough materials to repair the ship's hull.

To repair the ship, the captain needs:

At least 5 wood planks for every 1 unit of damage
At least 2 nails for every 1 wood plank used
Use basic logical operators and variable assignments to check if the captain has sufficient materials.

Parameters:

wood_planks (int): The number of wood planks available
nails (int): The number of nails available
damage_size (int): The size of the damage to the hull
The function returns a boolean value: True if the captain has enough materials to repair the ship, False otherwise.

#### 23 - Deliver Two Lines in Reverse Order
Read two lines of text. Print the second line first and the first line second, on separate output lines. Each input line contains 1-60 ASCII letters, digits or spaces and has no leading or trailing space. Preserve internal spaces and letter case.

End each output line with a newline. Print only the requested output, with no input prompts.

```
first = input()
second = input()
print(second)
print(first)
```

#### 22 - Show a Balance After Each Update
Read a starting balance, a deposit and a withdrawal on separate lines. Print the balance after adding the deposit. Then subtract the withdrawal from that updated balance and print the final balance on the next line. All three inputs are from 0 to 1000. A negative final balance is allowed.

End each output line with a newline. Print only the requested output, with no input prompts.
```
balance = int(input())
deposit = int(input())
withdrawal = int(input())
balance += deposit
print(balance)
balance -= withdrawal
print(balance)
```

#### 21 - Exchange Two Stored Numbers
Read two integers on separate lines. Exchange their values and print the resulting first value followed by the resulting second value, separated by one space. Each input is from -1000 to 1000. For inputs 4 and 9, print 9 4.

End each output line with a newline. Print only the requested output, with no input prompts.

```
a = int(input())
b = int(input())
saved = a
a = b
b = saved
print(a, b)
```

#### 20 - Describe the Order of Two Numbers
Read two integers on separate lines. Print LESS, EQUAL or GREATER to describe the first number compared with the second. Both inputs are from -10000 to 10000.

End each output line with a newline. Print only the requested output, with no input prompts.
```
a = int(input())
b = int(input())
if a < b:
    print("LESS")
else:
    if a == b:
        print("EQUAL")
    else:
        print("GREATER")

```

#### 19 - Print a Two-Line Parcel Label
Read an item name on the first line and an integer quantity on the second. Print Item: followed by the name, then Quantity: followed by the quantity on the next line. Each colon is followed by one space. The name contains 1-60 ASCII letters and internal spaces. Quantity is from 0 to 1000.

End each output line with a newline. Print only the requested output, with no input prompts.
```
name = input()
quantity = int(input())
print("Item:", name)
print("Quantity:", quantity)

```

#### 18 - Compare Two Groupings of an Expression
Read integers a, b and c on separate lines. Print a + b * c on the first output line and (a + b) * c on the second. Each input is from 0 to 100.

End each output line with a newline. Print only the requested output, with no input prompts.
```
a = int(input())
b = int(input())
c = int(input())
print(a + b * c)
print((a + b) * c)
```

#### 17 - Loyalty Program Validator

Check if the username is valid (3-15 characters, letters/numbers/underscores only, can't start with a number), verify the balance is a valid decimal number, and calculate the estimated wait time (5 minutes per customer ahead in queue). Print "Valid" or "Invalid" for each check, followed by the wait time in minutes.

#### 16 - Romantic Picnic Cost Calculator
Write a function calculate_picnic_cost that takes sandwich_price, drink_price, dessert_price, flower_price and returns a formatted romantic message with the total cost.

The function calculates the total cost of all picnic items and creates a romantic summary message.

Parameters:
sandwich_price (float): Price of sandwiches
drink_price (float): Price of drinks
dessert_price (float): Price of desserts
flower_price (float): Price of flowers
Returns: A formatted string with basket contents and total cost. Format: "Our romantic picnic basket contains sandwiches, drinks, desserts, and flowers for $X.XX total"


#### 15 - Opening Night Guest Count & Final Sales
Create a program that reads a sentence from the guest list and counts how many words start with a vowel (a, e, i, o, u - case insensitive). Then read a list of ticket prices (one per line) (one per line until the end of input) (one per line) and calculate the sum of the last two prices.

Print the vowel count on the first line and the sum of the last two prices on the second line.

#### 14 - Counting Notes and Buying Cornice
Create a program that reads a renovation note and counts how many words are in it. Then, read your budget and the price per cornice piece, and calculate how many complete pieces you can afford to buy.

Print the word count first, then the number of pieces you can purchase (remember: only whole pieces!).

#### 13 - Aquarium Management System
Create a program that manages three different calculations for the damselfish aquarium exhibit. Your program should read a calculation type (1, 2, or 3) and then perform the corresponding operation:

Type 1 - Penalty Calculator: Read a violation count and calculate the penalty. Start with a base of 50, add 25 per violation, then add 10% of that subtotal for each violation beyond the first. Print the penalty rounded down.

Type 2 - Arrangement Counter: Read three space-separated numbers: n (total specimens), r (specimens to arrange), and P (a prime number). Calculate how many ways to arrange r specimens from n total, then print the result modulo P. This is nPr mod P, where nPr = n!/(n-r)!.

Type 3 - Twin Prime Finder: Read a number N and find all twin prime pairs up to N. Twin primes are pairs like (3,5) or (11,13) that differ by exactly 2. Print each pair on a separate line as "p1 p2".

#### 12 - Assign Moving Crew by Building Type
Write a function assign_crew that takes building_description, unit_number and returns a formatted crew assignment message.

The function checks if "adobe" appears anywhere in the building description and assigns the appropriate moving crew type ("Specialized" if "adobe" is present, otherwise "Standard").

Parameters:
building_description (str): Description of the building
unit_number (int): The apartment unit number
Returns: Crew assignment message. Format: Unit [unit_number]: [crew_type] crew assigned

#### 11 - Family Reunion Name Tags
Write a function create_name_tag that takes first_name, last_name and returns a formatted name tag string.

The function creates a name tag for family reunion guests with proper formatting for easy identification.

Parameters:
first_name (str): The guest's first name
last_name (str): The guest's last name
Returns: A formatted name tag string. Format: Hello, my name is [LAST NAME], [first name]

```
def create_name_tag(first_name, last_name):
    return f"Hello, my name is {last_name.upper()}, {first_name.lower()}"
```

#### 10 - Mountain Trail Recommendation
Write a function recommend_trail that takes hiker_name, experience_years and returns a personalized trail recommendation message.

The function determines the appropriate trail based on hiking experience and creates a customized message for the hiker.

Conditions:
Less than 2 years experience: recommend "Beginner Trail"
2 or more years experience: recommend "Advanced Trail"

Parameters:
hiker_name (str): The hiker's name
experience_years (int): Years of hiking experience
Returns: A personalized recommendation message. Format: Hello [name]! Based on your [years] years of experience, we recommend the [trail type] for your mountain adventure.
```
def recommend_trail(hiker_name, experience_years):
    if experience_years < 2:
        trail_type = "Beginner Trail"
    else:
        trail_type = "Advanced Trail"
    
    return f"Hello {hiker_name}! Based on your {experience_years} years of experience, we recommend the {trail_type} for your mountain adventure."
```
#### 9 - Plant Growth Report Generator
Create a function named create_plant_report that receives plant_name and height as its parameters.

As a botanist in a university laboratory, you need to create a simple plant growth report for your lab records. Your task is to combine the plant's name and its current height into a formatted string.

Parameters:
plant_name (str): The name of the plant being studied.
height (int): The current height of the plant in centimeters.
The function should return a string that combines the plant name and height into a formatted report message. The message should be in the following format: "The [plant_name] plant has grown to [height] cm tall."
```
def create_plant_report(plant_name, height):
    return f"The {plant_name} plant has grown to {height} cm tall."
```

#### 8 - Prepare a Welcome for the New Family Pet
Create a function named prepare_pet_welcome that receives pet_name, pet_type, and initial_supplies as its parameters.

The function should help a family prepare a welcome message and a list of pet supplies for their new pet.

Your task is to create a personalized welcome message using the pet's name and type, and then add three essential items to the supplies list based on the pet's type.

Parameters:

pet_name (str): The name of the new pet.
pet_type (str): The type of pet (e.g., "dog", "cat", "hamster").
initial_supplies (list): A list of supplies the family already has.
The function should perform the following operations:

Create a welcome message using string concatenation in the format: "Welcome home, [pet_name] the [pet_type]!"
Add three essential items to the supplies list based on the pet type (case-insensitive):
For a dog: add "leash", "dog food", and "chew toy"
For a cat: add "litter box", "cat food", and "scratching post"
For any other pet type: add "cage", "food", and "toys"
The function returns a dictionary with two keys: "welcome_message" (string) containing the personalized welcome message, and "supplies" (list) containing the updated supplies list., and "supplies" (list) containing the updated list of supplies.

#### 7 - Family Reunion Activity Planner
Write a function plan_activity that takes interest and returns the appropriate activity for a family member based on their interest.

The function assigns specific activities for certain interests, with a default activity for everyone else.

Conditions:
If interest is "serology", return "Lab Tour"
If interest is "shakespeare", return "Shakespeare Reading"
For any other interest, return "Beach Party"
Parameters:
interest (str): The family member's area of interest
Returns: The assigned activity name as a string. Format: "Lab Tour"

```
def plan_activity(interest):
    if interest == "serology":
        return "Lab Tour"
    elif interest == "shakespeare":
        return "Shakespeare Reading"
    else:
        return "Beach Party"
```

#### 6 - Strifeproof Multiplication
You are given two numbers as input, num1 and num2.

Your task is to calculate their product and store the result in a variable named product.

Check the test cases to see the inputs and the expected outputs.
```
num1 = int(input()) # Don't change this line
num2 = int(input()) # Don't change this line
product = num1 * num2
print("product =", product) # Don't change this line
```

#### 5 - Reunion Helper
Create a program that helps organize a family reunion with two tasks. First, read two integers and find the leading digit of the first number raised to the power of the second (this helps estimate large quantities). Then, read a text message and rearrange it by moving all consonants to the beginning while keeping vowels (a, e, i, o, u), spaces, and punctuation after them—all in their original order.
```
# Read the two integers
base = int(input())
exponent = int(input())

# Calculate base^exponent and find the leading digit
result = base ** exponent
leading_digit = int(str(result)[0])
print(leading_digit)

# Read the text message
message = input()

# Define vowels (both lowercase and uppercase)
vowels = "aeiouAEIOU"

# Separate consonants and non-consonants (vowels, spaces, punctuation)
consonants = []
non_consonants = []

for char in message:
    if char.isalpha() and char not in vowels:
        # It's a consonant
        consonants.append(char)
    else:
        # It's a vowel, space, or punctuation
        non_consonants.append(char)

# Combine consonants first, then non-consonants
rearranged = ''.join(consonants) + ''.join(non_consonants)
print(rearranged)
```

#### 4 - Leechkin Loop
Print numbers from 1 to 10, skipping 7.
```
for i in range(1, 11):
    if i == 7:
        continue
    print(i)
```

#### 3 - Computer Lab Budget Calculator
Write a function calculate_lab_budget that takes computer_cost, monitor_cost and returns a formatted budget breakdown string.

The function calculates the total cost for setting up the community center's computer lab and creates a budget summary.

Parameters:
computer_cost (int): Cost of computers in dollars
monitor_cost (int): Cost of monitors in dollars
Returns: Budget breakdown string. Format: Computers: $X, Monitors: $Y, Total: $Z


```
def calculate_lab_budget(computer_cost, monitor_cost):
    total_cost = computer_cost + monitor_cost
    return f"Computers: ${computer_cost}, Monitors: ${monitor_cost}, Total: ${total_cost}"
```

#### 2 - String Repetition with Arrogator
Define a string variable phrase with the value 'arrogator ' and print it 5 times in one line.
```
phrase = 'arrogator '
print(phrase * 5)
```

#### 1 - Mystery of the Trireme
Fill in the missing values for ship_speed and rowers_strength so that the code inside the if statement will be executed.
```
ship_speed = 15
rowers_strength = 6

# Don't change below this line
power = 0
if ship_speed > 10 and rowers_strength > 5:
    power = 5

power += 3
print("power =", power)
```
### August

#### 31 - Welcome to the Eld World
Store Welcome to the Eld World in a variable eld. Print the variable followed by ! using print.
```
eld = 'Welcome to the Eld World'
print(eld + '!')
```
#### 30 - Superexiguity Challenge
Write a program that receives an integer as input and prints 'Even' if the number is even and 'Odd' if the number is odd.
```
number = int(input())
if number % 2 == 0:
    print('Even')
else:
    print('Odd')
```
#### 29 - Vexillate String Operations
Beginner
Store a string input in input_string.

Create and print a new string: "Vexillate says: " followed by input_string.

```
input_string = input() # Don't change this line
output_string = "Vexillate says: " + input_string
print(output_string)
```
#### 28 - The Elysian Equation
Replace the question marks in the variables x and y so that result equals 21.
```
x = 5
y = 2
result = (x + y) * (x - y)
print("result =", result)
```
#### 27 - Python Variables with Casimiroa
Define two variables: fruit with the value "Casimiroa" and color with the value "green". Print a sentence using these variables.
```
fruit = "Casimiroa"
color = "green"
print(f"The {fruit} is {color}.")
```

#### 26 - Yard Sale Helper
Create a program that helps manage a neighborhood yard sale. You'll receive a list of item prices and need to calculate the total revenue from the first two items by multiplying their prices together. Then, check if a seller's phone number follows the valid format: XXX-XXX-XXXX (like 555-123-4567).

Print the product of the first two prices on one line, then print "Valid" or "Invalid" based on whether the phone number matches the correct format.

#### 25 - Welcome Home Organizer
Create a program that helps organize a new home with three essential tasks: building a room inventory system, calculating daily calorie needs for the homeowner's new active lifestyle, and ensuring furniture dimensions fit within room constraints.

For the inventory, read room-item pairs and then answer queries about where items are located. For calories, use the formula: base = weight × 15, adjust for activity level (sedentary +0%, moderate +20%, active +40%), then adjust for goal (lose -500, maintain +0, gain +500). For furniture, clip each dimension to fit within the maximum room dimensions—if a piece is too large, reduce it to the room's limit.
