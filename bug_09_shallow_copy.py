DEFAULT = {"theme": "light", "meta": {"verbose": True}}
def get_config(overrides):
    user_conf = DEFAULT.copy() # BUG: Shallow copy
    if "verbose" in overrides:
        user_conf["meta"]["verbose"] = overrides["verbose"]
    return user_conf