try:
    num_1 = int(input('\nEnter First Number: '))
    num_2 = int(input('\nEnter Second Number: '))

    print("\nChose An Operator: \n",
          "1. Add\n",
          "2. Subtract\n",
          "3. Multiply\n",
          "4. Divide\n")
    cal = int(input().strip().lower())

    if cal == 1:
        ans = num_1 + num_2
    elif cal == 2:
        ans = num_1 - num_2
    elif cal == 3:
        ans = num_1 * num_2
    elif cal == 4:
        try:
            ans = num_1 // num_2
        except ZeroDivisionError:
            print("\nError! Can't Divide by Zero.")
            ans = None
    else:
        print("\nInvalid Operations!")
        ans = None
    
    if ans is not None:
        print(f"\nThe Answer is: {ans}")

except ValueError:
    print("\nInvalid Input! Please Enter Valid Number.")
