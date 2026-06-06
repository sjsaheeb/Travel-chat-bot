context = {
    "customer_name": None,
    "favorite_destination": None,
    "last_search": None,
    "pending_booking": False
}


def set_context(key, value):

    context[key] = value


def get_context(key):

    return context.get(key)


def clear_context():

    context["last_search"] = None
    context["pending_booking"] = False
