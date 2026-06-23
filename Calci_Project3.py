# Project 3: Basic Data Analyzer
# Use a list of sample numbers and compute: sum, average, max, min, even/odd count.

list = []

while True:
    nums = input("Enter numbers  (type 'done' to stop): ")

    if nums.lower() == "done":
        break
    list.append(nums)
    print(list)

def View():
    print(list)
    
def Summ():
    print(sum(list))

def avgg():
    print("Average: ", sum(list) / len(list))

def maxi():
    print("MAximum in list: ", max(list))

def minn():
    print("Minimum no in list: ", min(list))

def evenoddCount():
    for i in list:
        x = 0
        if i % 2 ==0:
            x.append(i)
            print("Even count: ",len(x))
            print("Odd Count: ", len(list) - len(x))
        break

def main():
    if __name__ == "__main__":
        while True:
            print("Basic Data Analyzer\n")
            print("1. View List")
            print("2. sum ")
            print("3. average")
            print("4. max")
            print("5. min")
            print("6. Even & Odd count")
            
            choice = int(input("\nEnter your choice: "))
            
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
                evenoddCount(list)
            else:
                print("Invalid choice")
                break

main()

