import random
import time

MIN_INTEGER = 2
MAX_INTEGER = 12
OPERATORS = ["+", "-", "*"]
TOTAL_PROBLEMS = 10

def generate_problem():
    left = random.randint(MIN_INTEGER, MAX_INTEGER)
    right = random.randint(MIN_INTEGER, MAX_INTEGER)
    operator = random.choice(OPERATORS)
    expr = str(left) + " "+ operator+" "+ str(right)
    answer = eval(expr)
    return expr, answer

start_time = time.time()
input("Press enter to start solve problems:")
print("=================================")

correct_answer = 0
for i in range(TOTAL_PROBLEMS):
    expr, answer = generate_problem()
    guess = input("Problem #"+str(i+1)+": "+expr +" = ")
    # print(guess, answer)
    if str(guess) == str(answer):
        correct_answer += 1

print("==================================")
end_time = time.time()
print("Solved problem in ", round(end_time - start_time),"seconds")
print("Well done, Your correct answers:",correct_answer)
print("Sad, Your worng answers:",TOTAL_PROBLEMS - correct_answer)