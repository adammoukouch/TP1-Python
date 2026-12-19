from functools import wraps


def valider_positif(*indices):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for idx in indices:
                if idx < len(args):
                    valeur = args[idx]
                    if not isinstance(valeur, (int, float)) or valeur <= 0:
                        raise ValueError(f"L'argument à l'index {idx} doit être positif")
            return func(*args, **kwargs)
        return wrapper
    return decorator
