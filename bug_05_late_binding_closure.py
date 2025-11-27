def register_handlers():
    handlers = []
    for i in range(5):
        handlers.append(lambda: print(f"Button {i} clicked")) # BUG: Late binding
    return handlers
buttons = register_handlers()
buttons[0]()