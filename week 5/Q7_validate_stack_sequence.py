# Q7 – Validate a push/pop sequence on a stack

def validate_stack_sequence(pushed, popped):
    """Return True if the given pushed/popped sequence is a valid stack operation order.
    Simulates the stack: push elements in order; whenever the top matches the
    next expected pop value, pop it.
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []
    pop_idx = 0
    for val in pushed:
        stack.append(val)
        # Pop as many as match the expected pop sequence
        while stack and pop_idx < len(popped) and stack[-1] == popped[pop_idx]:
            stack.pop()
            pop_idx += 1
    return pop_idx == len(popped)


if __name__ == "__main__":
    pushed = [1, 2, 3, 4, 5]
    popped_valid = [4, 5, 3, 2, 1]
    popped_invalid = [4, 3, 5, 1, 2]

    print("Valid sequence:", validate_stack_sequence(pushed, popped_valid))    # True
    print("Invalid sequence:", validate_stack_sequence(pushed, popped_invalid))  # False
