while True:
    try:
        a = int(input("Enter first value: "))
        b = int(input("Enter second value: "))
        
        # Forcefully check division
        result = a / b
        print(f"✅ The result of {a} / {b} is: {result}")

    except ZeroDivisionError:
        print("❌ Cannot divide by zero! This is ZeroDivisionError.")

    except ValueError:
        print("❌ Invalid input! Enter numbers only.")

    except Exception as e:
        print(f"⚠️ Unknown error: {e}")
