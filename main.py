#this is a weather analyser of 5 day temps
def avg_temp():
    while True:
        try:
            a=float(input("Enter the first day temp(in celcius): "))
            b=float(input("Enter the second day temp(in celcius): "))
            c=float(input("Enter the third day temp(in celcius): "))
            d=float(input("Enter the fourth day temp(in celcius): "))
            e=float(input("Enter the fifth day temp(in celcius): "))
            avg=(a+b+c+d+e)/5
            print("The average temp of the 5 days is: ",avg)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        print("Do you want to calculate the average temp again? (yes/no)")
        choice=input().lower()
        if choice=="yes":
            continue
        elif choice=="no":
            print("Thank you for using the weather analyser.")
            break
        else:
            print("Invalid choice. Exiting the program.")
            break




def temp_analyser(a,b,c,d,e):
    temps=[a,b,c,d,e]
    print("The temperatures of the 5 days are: ",temps)
    avg_temp=sum(temps)/len(temps)
    print("The average temp of the 5 days is: ",avg_temp)
    max_temp=max(temps)
    min_temp=min(temps)
    print("The maximum temp of the 5 days is: ",max_temp)
    print("The minimum temp of the 5 days is: ",min_temp)

def temp_analyser_upgraded():
    while True:
        try:
            temps=[]
            for i in range(5):
                t=float(input(f"Enter the temp of day {i+1} (in celcius): "))
                temps.append(t)
            print("The temperatures of the 5 days are: ",temps)
            avg_temp=sum(temps)/len(temps)
            print("The average temp of the 5 days is: ",avg_temp)
            max_temp=max(temps)
            min_temp=min(temps)
            print("The maximum temp of the 5 days is: ",max_temp)
            print("The minimum temp of the 5 days is: ",min_temp)
            print("the range of the temps is: ",max_temp-min_temp)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        print("Do you want to analyse the temps again? (yes/no)")
        choice=input().lower()
        if choice=="yes":
            continue
        elif choice=="no":
            print("Thank you for using the weather analyser.")
            break
        else:
            print("Invalid choice. Exiting the program.")
            break
temp_analyser_upgraded()
