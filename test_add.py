from code_add import add, sum_num

input = "./input_numbers.txt"

def test_add_two_numbers():    
    assert add(2, 3) == 5

def test_add_negative_numbers():    
    assert add(-2, -3) == -5

# new task: test input from file
def test_sum_num():
    assert sum_num(input) == 60