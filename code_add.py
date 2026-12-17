def add(a, b):
    return a + b

# new task: use input form file
def sum_num(input="./input_numbers.txt"):
    total = 0
    with open(input) as f:
        for line in f:
            total += int(line)
    return total

# to run the functions directly without calling pytest
if __name__ == "__main__":
    print("Add two numbers (2, 3):", add(2, 3))
    print("Sum numbers from file:", sum_num())