def clean_requests(req_list):
    for req in req_list:
        if "invalid" in req:
            req_list.remove(req) # BUG: Modifying list while iterating
    return req_list