initialprinicipalbalance = float(input("Enter the initial principal balance: "))
annualinterestrate = float(input("Enter the annual interest rate (as a percentage): "))
numberofyears = int(input("Enter the number of years the money is invested: "))
finalamount = initialprinicipalbalance * (1 + annualinterestrate / 100) ** numberofyears
print(f"The final amount after {numberofyears} years is: ${finalamount:.4f}")
