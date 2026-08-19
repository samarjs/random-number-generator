import random
import string


def random_int(min_val, max_val, seed=None):
    if min_val > max_val:
        raise ValueError("min_val must be <= max_val")

    rng = random.Random(seed)
    return rng.randint(min_val, max_val)


def random_float(min_val, max_val, precision=2, seed=None):
    if min_val > max_val:
        raise ValueError("min_val must be <= max_val")

    rng = random.Random(seed)
    return round(rng.uniform(min_val, max_val), precision)


def random_list(min_val, max_val, count, unique=False, seed=None):
    rng = random.Random(seed)

    if unique:
        return rng.sample(range(min_val, max_val + 1), count)

    return [rng.randint(min_val, max_val) for _ in range(count)]


def random_choice(items, seed=None):
    rng = random.Random(seed)
    return rng.choice(items)


def random_string(length, seed=None):
    rng = random.Random(seed)
    chars = string.ascii_letters + string.digits

    return "".join(rng.choice(chars) for _ in range(length))