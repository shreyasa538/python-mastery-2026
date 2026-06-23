# Project 3: Basic Data Analyzer

numbers = []

while True:
    num = input("Enter numbers (type 'done' to stop): ")

    if num.lower() == "done":
        break

    numbers.append(int(num))

def View():
    print("List:", numbers)

def Summ():
    print("Sum:", sum(numbers))

def avgg():
    print("Average:", sum(numbers) / len(numbers))

def maxi():
    print("Maximum:", max(numbers))

def minn():
    print("Minimum:", min(numbers))

def evenoddCount():
    even_count = 0
    odd_count = 0

    for i in numbers:
        if i % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    print("Even Count:", even_count)
    print("Odd Count:", odd_count)

def main():
    while True:
        print("\n===== Basic Data Analyzer =====")
        print("1. View List")
        print("2. Sum")
        print("3. Average")
        print("4. Maximum")
        print("5. Minimum")
        print("6. Even & Odd Count")
        print("7. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            View()

        elif choice == 2:
            Summ()

        elif choice == 3:
            avgg()

        elif choice == 4:
            maxi()

        elif choice == 5:
            minn()

        elif choice == 6:
            evenoddCount()

        elif choice == 7:
            print("Exiting...")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()