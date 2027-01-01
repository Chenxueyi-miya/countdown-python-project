import random
def generate_target():
    """
    A1: Generate random 3-digit target number between 100-999 inclusive.
    returns:
        int: target number
    """

def generate_six_numbers():
    """
    A2: Generate six numbers for number round.
    Mix small numbers (1,10) and large numbers pool[25,50,75,100].
    We pick 1 to 4 large numbers, the rest are small numbers.
    returns:
        list[int]: six numbers
    """
    big_nums = [25,50,75,100]
    small_nums = list(range(1,11))
    six = []

    n_large = random.randint(1,4)
    for _ in range(n_large):
        six.append(random.choice(big_nums))

    while len(six) < 6:
        six.append(random.choice(small_nums))

    random.shuffle(six)
    return six

def report_difference(target,guess):
    """
    A4: Measure the difference between the target and the player's guess, |T-g|, and
report how close the player was.
        target(int): the target 3-digit number
        guess(int): the player's calculate result
    return:
        int: absolute difference between target and guess
    """
    difference = abs(target - guess)
    if difference == 0:
        print("Excellent!")
    else:
        print("you are off by {difference}.")
    return difference

def caculate_numbers_score(target, guess):
    """
    A5: Calculates the score based on S = 100 - floor(|T-g| / 10), clamp to [0, 100].
        target(int): the target 3-digit number
        guess(int): the player's calculate result
    returns:
        int: score between 0 and 100
    """
    difference = abs(target - guess)
    score = 100 - (difference // 10)
    if score < 0:
        return 0
    if score > 100:
        return 100
    return score

def check_expression(expression,available_numbers):
    """
    A3: Check the user's arithmetic expression.
        expression(str): math expression entered by user
        available_numbers (list[int]): the six numbers given in the round.
    returns:
        int | None: valid positive integer result, or None if invalid
    """
    try:
        for character in expression:
            if character not in "0123456789+-*/() ":
                print("Invalid input: illegal character used.")
                return None
            
        spaced = expression
        for operator in "+-*/":
            spaced = spaced.replace(operator, " " + operator + " ")
            tokens = spaced.split()

            if not tokens or len(tokens) % 2 == o:
                print("Invaalid input: wrong format.")
                return None

        nums_left = list(available_numbers)
        for i in range(0, len(tokens), 2):
            if not tokens[i],isdigit():
                print("Invalid input: expected a number.")
                return None
            num = int(tokens[i])
            if num in nums_left:
                nums_left.remove(num)
            else:
                print("Invalid input: number not avaliable or used twice.")
                return None
        result = int(tokens[0])
        for i in range(1, len(tokens), 2):
            operator = tokens[i]
            next_num = int(tokens[i + 1])

            if operator == '+':
                result = result + next_num
            elif operator == '-':
                result = result - next_num
            elif operator == '*':
                result = result * next_num
            elif operator == '/':
                result = result / next_num
            else:
                print("Invalid input: invalid operator.")
                return None
        return result
    except Exception:
        print("Invalid input: wrong format.")
        return None
        