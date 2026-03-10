year=2026
if year == 2026:    
    print("The current year is 2026.")
    birth_year = int(input("Enter your birth year\n: "))
    age = year - birth_year
    print("You are", age, "years old.")   
    name = input("What is your name? ") 
    print("Hello, " + name + "!")
    gender = input("What is your gender? (male/female/other): ")
    if gender.lower() == "male":
        print("You          are a   man.")
    elif gender.lower() == "female":
        print("You are a woman.")
    else:     print("You are non-binary or prefer not to say.")
    favorite_color = input("What is your favorite color? ")
    print("Your favorite color is " + favorite_color + ".")
    is_valid=False
    
while is_valid==False:   
     id_number = input("Enter your ID number (must be 11 digits): ").upper()
     numbers=id_number[0:8]
     letters=id_number[8:9]
     partC=id_number[9:11]
     
     if len(id_number) == 11 and numbers.isdigit() and letters.isalpha() and partC.isdigit():
        print("ID number is valid.")
        is_valid=True
        print("Welcome, " + name + "!" + "Your ID number is " + id_number + "!" + "Your favorite color is " + favorite_color + "!" + "You are " + gender + "!" + "You are from Zimbabwe!")
     else:
        print("Invalid ID number. Please try again.")
        
              echo "# age_calculator" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/munyaradzichakwenya60-coder/age_calculator.git
git push -u origin main