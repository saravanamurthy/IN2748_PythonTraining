# Q2 – Evaluate a postfix (Reverse Polish Notation) expression

def eval_postfix(tokens):
    """Evaluate a postfix expression given as a list of string tokens.
    Uses a stack: push operands; when an operator is found, pop two operands,
    apply the operator, and push the result back.
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []
    operators = {'+', '-', '*', '/'}
    for token in tokens:
        if token in operators:
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                stack.append(int(a / b))  # truncate towards zero
        else:
            stack.append(int(token))
    return stack[0]


if __name__ == "__main__":
    expr = ['2', '1', '+', '3', '*']
    print("Result:", eval_postfix(expr))  # Output: 9
    expr2 = ['4', '13', '5', '/', '+']
    print("Result:", eval_postfix(expr2))  # Output: 6
