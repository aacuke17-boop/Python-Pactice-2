def generate_id(data: dict):
    """
    Returns the smallest available ID as a zero-padded string.
    """

    for i in range(1, 1_000_000):
        if i not in {int(k) for k in data.keys()}:
            return f"{i:07d}"

    raise ValueError("No available IDs left")