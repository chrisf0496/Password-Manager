#Calculates the Password and gives it a rating
import string


class PasswordScore:
    def evaluate(password, user):
        score = 0
        suggestions = []

        #check length
        length = len(password)
        if length < 8:
            suggestions.append("Make the password longer.")
        elif 8 <= length <= 11:
            score += 1
        elif 12 <= length <= 15:
            score += 2
        else:
            score += 3
        
        #check character sets
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in string.punctuation for c in password)

        count = sum([has_lower, has_upper, has_digit, has_special])
        score += count

        #check repetition

        if PasswordScore._has_repetitions(password):
             score -= 1
             suggestions.append("Use less of the same character")
        

        #check sequences

        if PasswordScore._has_sequence(password):
             score -= 1
             suggestions.append("Remove any common sequences from the password (ex. 1234, asdf, qwerty)")

        #check dictionary words

        if PasswordScore._has_dictwords(password):
             score -= 1
             suggestions.append("Remove any common words from the password (ex password, user, baseball, entry)")

        #checks if username is in the password

        if PasswordScore._includes_username(password, user):
             score -= 1
             suggestions.append("Do not include your username in the password.")


        #Score Label
        if score <= 2:
             label = "Weak"
        elif score <= 5:
             label = "Okay"
        else:
             label = "Strong"

        #returns label, score, suggestions

        return score, label, suggestions        












    def _has_repetitions(pwd):
            return any(pwd.count(c) > len(pwd) * 0.4 for c in set(pwd))
    
    def _has_sequence(pwd):
         common_sequences = ["password", "1234", "qwerty", "asdfg", "zxcvb", "0987", "poiuy", "lkjhg", "mnbv", "1q2w3e", "admin", "demo", "letmein", "opensesame", "batman", "superman", "pokemon", "zelda", "mario", "lakers", "louvre", "manchester", "london", "thor", "elsa", "barbie", "spiderman", "abcd"]
         pwd_lower = pwd.lower()
         return any(seq in pwd_lower for seq in common_sequences)
    
    def _has_dictwords(pwd):
         common_words = ["password","football", "baseball", "root", "pussy", "boobs", "hockey", "basketball", "golf", "fuck", "shit", "access", "pass", "entry", "enter", "secret", "admin", "testing", "welcome", "login", "open", "forget", "unlock", "administrator", "dragon", "princess", "master", "love", "love", "whatever", "ranger", "summer", "guitar", "pepper", "ginger", "guest", "joker", "link", "killer", "computer", "internet", "yankees", "diamond", "bananas", "user"]
         pwd_lower = pwd.lower()
         return any (word in pwd_lower for word in common_words)
    
    def _includes_username(pwd, name):
         username_lower = name.lower()
         pwd_lower = pwd.lower()
         return username_lower in pwd_lower