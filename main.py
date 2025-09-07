def arithmetic_arranger(problems, show_answers=True):
    problems_and_result = []
    if len(problems) > 5:
        return 'Error: Too many problems.'
    for problem in problems:
        problem_list = problem.split(" ")
        print(problem_list)

        if problem_list[1] != '+' and problem_list[1] != '-':
            return "Error: Operator must be '+' or '-'."
        
        if not problem_list[2].isdigit():
            return ValueError('Error: Numbers must only contain digits.')
        
        if len(problem_list[0]) > 4 or len(problem_list[2]) > 4:
            return "Error: Numbers cannot be more than four digits."
        
        if problem_list[1] == "+":
            result = int(problem_list[0]) + int(problem_list[2])

        elif problem_list[1] == "-":
            result = int(problem_list[0]) - int(problem_list[2])

        print(result)
        problem_list.append(str(result))

        problems_and_result.append(problem_list)
    problems = problems_and_result
    print(problems)

# Formatting
    line1 = ""
    line2 = ""
    line3 = ""
    line4 = ""

    for problem in problems:
        num1, operator, num2, result = problem
        
        width = max(len(num1), len(num2)) + 2

        formatted_num1 = num1.rjust(width)
        formatted_num2 = operator + " " + num2.rjust(width - 2)
        formatted_dashes = "-" * width
        formatted_result = result.rjust(width)

        line1 += formatted_num1 + "    "
        line2 += formatted_num2 + "    "
        line3 += formatted_dashes + "    "
        line4 += formatted_result + "    "

    if show_answers == True:
        return (
            line1.rstrip() + '\n' +
            line2.rstrip() + '\n' +
            line3.rstrip() + '\n' +
            line4.rstrip()
        )
    else:
        return (
            line1.rstrip() + '\n' +
            line2.rstrip() + '\n' +
            line3.rstrip()
        )

problem_set = ["98 + 385", "3801 - 2", "45 + 43", "123 + 49"]

print(f'\nFinal Print: \n{arithmetic_arranger(problem_set)}')