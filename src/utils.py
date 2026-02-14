import random


def generate_number():
    """Genera un número secreto de 4 dígitos distintos (0-9)."""
    digits = list("0123456789")
    random.shuffle(digits)
    return "".join(digits[:4])


def validate_num(input):
    """Valida que la entrada del usuario sea exactamente 4 dígitos sin repetición."""
    if input is None:
        return False
    s = str(input).strip()
    if len(s) != 4:
        return False
    if not s.isdigit():
        return False
    if len(set(s)) != 4:
        return False
    return True


def compare_nums(secret, guess):
    """
    Compara el intento con el número secreto.
    Devuelve (fijas, picas):
    - fijas: dígitos correctos en la posición correcta
    - picas: dígitos correctos en posición incorrecta
    """
    secret = str(secret)
    guess = str(guess)
    fijas = sum(1 for i in range(4) if secret[i] == guess[i])
    # Dígitos del secreto que no están en la posición correcta en guess
    secret_rest = [secret[i] for i in range(4) if secret[i] != guess[i]]
    guess_rest = [guess[i] for i in range(4) if secret[i] != guess[i]]
    picas = 0
    for d in guess_rest:
        if d in secret_rest:
            picas += 1
            secret_rest.remove(d)
    return (fijas, picas)
