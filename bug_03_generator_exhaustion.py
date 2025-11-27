def get_valid_numbers(data):
    return (x for x in data if x > 0)
def process_batch(numbers):
    print(f"Processing numbers: {list(numbers)}")
    total = sum(numbers) # BUG: Generator exhausted above
    return total
data = [10, -5, 20, 3]
process_batch(get_valid_numbers(data))