# Q6 – Group words by first letter using defaultdict
from collections import defaultdict

def group_by_first_letter(words):
    """Return a dict mapping each first letter to a list of words that start with it.
    Example: ['apple', 'avocado', 'banana'] -> {'a': ['apple', 'avocado'], 'b': ['banana']}
    """
    groups = defaultdict(list)
    for word in words:
        if word:  # ignore empty strings
            groups[word[0]].append(word)
    return dict(groups)  # convert to regular dict for nicer printing

# Example usage
if __name__ == "__main__":
    sample = ['apple', 'avocado', 'banana', 'cherry', 'blueberry']
    print(group_by_first_letter(sample))
