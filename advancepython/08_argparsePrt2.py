import argparse

parser = argparse.ArgumentParser(description="temp converter")

parser.add_argument("temp", type=float, help="tempersture value")

parser.add_argument("operation", choices=["to_celsius","to_fahrenheit"], help="Operation to perform")

args = parser.parse_args()

# print(args)

if(args.operation == "to_celsius"):
    result =  (args.temp - 32) * 5 / 9
    print(f"The result is {result: .2f}")

elif(args.operation == "to_fahrenheit"):
    result = (args.temp* 9/5) + 32
    print(f"The result is {result: .2f}")

else:
    print("Some error occurred")
 