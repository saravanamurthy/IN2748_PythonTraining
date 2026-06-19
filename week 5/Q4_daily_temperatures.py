# Q4 – Daily Temperatures (days until warmer temperature)

def daily_temperatures(temps):
    """Given a list of daily temperatures, return a list where each element
    is the number of days you would have to wait until a warmer temperature.
    If there is no future day with a warmer temperature, put 0.

    Uses a monotonic decreasing stack of indices.
    Time Complexity: O(n)  – each index is pushed and popped at most once.
    Space Complexity: O(n)
    """
    n = len(temps)
    result = [0] * n
    stack = []  # stores indices of temperatures not yet resolved

    for i in range(n):
        # Pop indices whose temperature is less than current
        while stack and temps[i] > temps[stack[-1]]:
            prev_index = stack.pop()
            result[prev_index] = i - prev_index
        stack.append(i)

    return result


if __name__ == "__main__":
    temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
    print("Days until warmer:", daily_temperatures(temperatures))
    # Output: [1, 1, 4, 2, 1, 1, 0, 0]
