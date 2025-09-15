first_name = input("first name: ")
last_name = input ("last name")
dob = input("date of birth(eeee_hh_ll):")

math = float(input("math grade:"))
english = float(input("english grade:"))
history = float(input("history grade:"))
science = float(input("science grade:"))

average = (math + english + history + science) / 4
if average > 12: 
    print('status:passed')
else:
    print("status:failed")    
