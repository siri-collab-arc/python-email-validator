import re

def validate_email(email):
    # RULE 1: Must contain '@' symbol
    if '@' not in email:
        return False

    # RULE 3: No more than one '@'
    if email.count('@') != 1:
        return False

    local, domain = email.split('@')

    # RULE 2: '@' cannot be at the start or end
    if not local or not domain:
        return False

    # RULE 5: Local part cannot start or end with period
    if local.startswith('.') or local.endswith('.'):
        return False

    # RULE 6: Domain must contain at least one period
    if '.' not in domain:
        return False

    # RULE 16: Last portion of domain must be at least 2 characters
    if len(domain.split('.')[-1]) < 2:
        return False

    # RULE 7: Valid characters check using regex
    pattern = r"(^[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+(\.[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+)*@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*$)"
    if not re.match(pattern, email):
        return False

    # Additional rule checks will be added next...

    return True


def main():
    with open("inputs.txt", "r") as file:
        emails = [line.strip() for line in file.readlines()]

    with open("results.txt", "w") as output:
        for email in emails:
            result = "VALID" if validate_email(email) else "INVALID"
            print(f"{email} → {result}")
            output.write(f"{email} → {result}\n")


if __name__ == "__main__":
    main()
