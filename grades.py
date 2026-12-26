def average(grades):
    """Return the average of a list of numbers. An empty list returns 0."""
    if not grades:
        return 0
    return sum(grades) / len(grades)
