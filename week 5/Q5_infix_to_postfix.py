# Q5 – Infix to Postfix conversion using Shunting‑Yard algorithm

def infix_to_postfix(expression: str) -> str:
    """Convert an infix expression string to postfix (Reverse Polish Notation).
    Supports +, -, *, / and parentheses. Operands must be single tokens.
    Example: '3 + 4 * 2' -> '3 4 2 * +'
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
    output = []
    op_stack = []
    tokens = expression.split()

    for token in tokens:
        if token.isdigit() or token.isalpha():
            # Operand goes straight to output
            output.append(token)
        elif token == '(':
            op_stack.append(token)
        elif token == ')':
            # Pop until matching '('
            while op_stack and op_stack[-1] != '(':
                output.append(op_stack.pop())
            op_stack.pop()  # discard the '('
        elif token in precedence:
            # Pop operators with greater or equal precedence (left‑associative)
            while (op_stack and op_stack[-1] != '(' and
                   op_stack[-1] in precedence and
                   precedence[op_stack[-1]] >= precedence[token]):
                output.append(op_stack.pop())
            op_stack.append(token)

    # Pop remaining operators
    while op_stack:
        output.append(op_stack.pop())

    return ' '.join(output)


if __name__ == "__main__":
    expr1 = "3 + 4 * 2"
    print(f"Infix:   {expr1}")
    print(f"Postfix: {infix_to_postfix(expr1)}")  # 3 4 2 * +

    expr2 = "( 3 + 4 ) * 2"
    print(f"Infix:   {expr2}")
    print(f"Postfix: {infix_to_postfix(expr2)}")  # 3 4 + 2 *
