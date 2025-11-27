def process_file(filename):
    try:
        f = open(filename, 'r')
    except FileNotFoundError as e:
        print("Error found")
    
    # BUG: 'e' is deleted from scope here in Python 3
    if 'e' in locals():
        print(f"Logging: {e}")