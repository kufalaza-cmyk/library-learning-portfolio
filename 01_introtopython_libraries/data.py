import random



# random_dataset.py - Save this file and import it for practice!

# ==================== PERSONAL INFORMATION ====================

first_names = [
    "James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
    "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
    "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa",
    "Matthew", "Betty", "Anthony", "Margaret", "Donald", "Sandra", "Mark", "Ashley",
    "Paul", "Kimberly", "Steven", "Emily", "Andrew", "Donna", "Kenneth", "Michelle",
    "George", "Carol", "Joshua", "Amanda", "Kevin", "Dorothy", "Brian", "Melissa",
    "Edward", "Deborah", "Ronald", "Stephanie", "Timothy", "Rebecca", "Jason", "Sharon",
    "Jeffrey", "Laura", "Ryan", "Cynthia", "Jacob", "Kathleen", "Gary", "Amy",
    "Nicholas", "Shirley", "Eric", "Angela", "Jonathan", "Helen", "Stephen", "Anna",
    "Larry", "Brenda", "Justin", "Pamela", "Scott", "Nicole", "Brandon", "Emma",
    "Benjamin", "Samantha", "Samuel", "Katherine", "Gregory", "Christine", "Alexander", "Debra",
    "Frank", "Rachel", "Patrick", "Carolyn", "Raymond", "Janet", "Jack", "Catherine",
    "Dennis", "Maria", "Jerry", "Heather", "Tyler", "Diane", "Aaron", "Ruth"
]

last_names = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas",
    "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White",
    "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young",
    "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
    "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell",
    "Carter", "Roberts", "Gomez", "Phillips", "Evans", "Turner", "Diaz", "Parker",
    "Cruz", "Edwards", "Collins", "Reyes", "Stewart", "Morris", "Morales", "Murphy",
    "Cook", "Rogers", "Gutierrez", "Ortiz", "Morgan", "Cooper", "Peterson", "Bailey",
    "Reed", "Kelly", "Howard", "Ramos", "Kim", "Cox", "Ward", "Richardson",
    "Watson", "Brooks", "Chavez", "Wood", "James", "Bennett", "Gray", "Mendoza",
    "Ruiz", "Hughes", "Price", "Alvarez", "Castillo", "Sanders", "Patel", "Myers"
]

# ==================== LOCATIONS ====================

street_names = [
    "Main Street", "Oak Avenue", "Maple Drive", "Cedar Lane", "Pine Street", 
    "Washington Avenue", "Park Avenue", "Elm Street", "Jefferson Avenue", "Lake Drive",
    "Hill Street", "Broadway", "Ridge Road", "Church Street", "High Street",
    "Market Street", "River Road", "Franklin Street", "Madison Avenue", "Walnut Street",
    "Chestnut Street", "Spruce Street", "Willow Drive", "Birch Lane", "Sycamore Road",
    "Ash Street", "Beechwood Drive", "Cedar Court", "Dogwood Lane", "Evergreen Drive",
    "Forest Avenue", "Green Street", "Holly Drive", "Ivy Lane", "Juniper Street",
    "Kingston Road", "Lexington Avenue", "Meadow Lane", "North Street", "Ocean Avenue",
    "Pacific Avenue", "Queens Boulevard", "Railroad Avenue", "School Street", "Sunset Boulevard",
    "Union Street", "Valley Road", "Victoria Terrace", "West Street", "Yorkshire Drive",
    "Academy Street", "Bridge Street", "Center Street", "Delaware Avenue", "East Street",
    "First Avenue", "Grand Avenue", "Harrison Street", "Indiana Avenue", "Jackson Street"
]

fake_cities = [
    "Springfield", "Riverside", "Fairview", "Centerville", "Franklin", "Greenville",
    "Bristol", "Clinton", "Georgetown", "Manchester", "Oxford", "Burlington",
    "Madison", "Chester", "Auburn", "Clayton", "Dayton", "Eden", "Florence",
    "Grafton", "Harrison", "Ipswich", "Jasper", "Kingston", "Lexington",
    "Milton", "Newport", "Oakland", "Plymouth", "Quincy", "Redwood",
    "Salem", "Trenton", "Union", "Valley", "Warren", "Xenia",
    "York", "Zion", "Arlington", "Beacon", "Crystal", "Dover",
    "Elkton", "Falls Church", "Gatesville", "Harbor City", "Independence", "Jamestown",
    "Kingsville", "Lakeside", "Mount Pleasant", "Northbrook", "Oceanview", "Pleasantville",
    "Quail Hollow", "Ridgefield", "Southport", "Twin Peaks", "Upland", "Victory",
    "Westfield", "Yarrow", "Amber", "Bayside", "Crestwood", "Diamond Bar"
]

states = [
    "Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado", 
    "Connecticut", "Delaware", "Florida", "Georgia", "Hawaii", "Idaho", 
    "Illinois", "Indiana", "Iowa", "Kansas", "Kentucky", "Louisiana", 
    "Maine", "Maryland", "Massachusetts", "Michigan", "Minnesota", "Mississippi", 
    "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey", 
    "New Mexico", "New York", "North Carolina", "North Dakota", "Ohio", "Oklahoma", 
    "Oregon", "Pennsylvania", "Rhode Island", "South Carolina", "South Dakota", 
    "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington", 
    "West Virginia", "Wisconsin", "Wyoming"
]

for num in range(100):
    first = random.choice(first_names)
    last = random.choice(last_names)

    phone = f"{random.randint(100, 999)}-555-{random.randint(1000, 9999)}"

    street_num = random.randint(100,999)
    street = random.choice(street_names)
    city = random.choice(fake_cities)
    state = random.choice(states)
    zip_code = random.randint(10000, 99999)
    address = f"{street_num} {street} St., {city} {state} {zip_code}"

    email = first.lower() + last.lower() + "aboguesemail.com"
    print(f"{first} {last}\n{address}\n{email}\n")