while True:
    first_performance = input("Please enter do you want positive or negative performance (positive/negative): ")
    print("_" * 90)

    if first_performance == "positive":
        start = int(input("please enter first number:"))
        stop = int(input("please enter second number:"))
        step = int(input("please enter third number:"))

        if start >= stop:
            print("invalid number!!!")
            break
        for i in range(start, stop+1, step):
            print(f"your number is:{i}")
    elif first_performance=="negative":
        start = int(input("please enter first number:"))
        stop = int(input("please enter second number:"))
        step = int(input("please enter third number:"))

        if start <= stop:
            print("invalid number!!!")
            break
        for i in range(start, stop-1, step):
            print(f"your number is:{i}")
    print("*"*90)
    continue_tab=input("do you want to continue:(yes,no):")
    if continue_tab=="no":
        break
print("thank you for using this program!!!")
