import secrets
import string




class PasswordGenerator:
    def generate(length=16):
        chars = [string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation]
        pass_chars = [secrets.choice(item) for item in chars]
        pool = "".join(chars)
                
        while len(pass_chars) < length:
            pass_chars.append(secrets.choice(pool))

        secrets.SystemRandom().shuffle(pass_chars)
        return "".join(pass_chars)
        