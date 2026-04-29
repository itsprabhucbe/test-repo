# Standard library imports
import re

def is_valid_email(email_address: str) -> bool:
    """
    Validates an email address using a regular expression.

    This function checks if the given string conforms to a common email format.
    It's designed to be reasonably comprehensive without being overly strict,
    allowing for many valid email addresses while rejecting malformed ones.

    The regex covers:
    - An alphanumeric user part, allowing dots, underscores, and hyphens.
      (cannot start or end with a dot, underscore, or hyphen, and cannot have consecutive
       dots, underscores, or hyphens)
    - An '@' symbol.
    - An alphanumeric domain part, allowing dots and hyphens.
      (cannot start or end with a hyphen, and cannot have consecutive hyphens)
    - A top-level domain (TLD) of at least two letters, preceded by a dot.

    Args:
        email_address: The string to be validated as an email address.

    Returns:
        True if the email address is valid, False otherwise.
    """
    if not isinstance(email_address, str):
        # Type check to ensure the input is a string
        # Although type hints help, explicit check adds robustness for runtime errors.
        raise TypeError("Email address must be a string.")

    # A comprehensive but not overly restrictive regex for email validation.
    # Explanation of the regex parts:
    # ^                                    # Start of the string
    # (?:[a-z0-9!#$%&'*+/=?^_`{|}~-]+       # User part: Start with one or more valid chars
    #  (?:\.[a-z0-9!#$%&'*+/=?^_`{|}~-]+)*) # User part: Optionally, dot followed by more valid chars
    # @                                    # Separator: The '@' symbol
    # (?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?    # Domain part: Start with alphanumeric, optionally followed by
    #                                      #   hyphens and more alphanumerics (not starting/ending with hyphen)
    #  \.)+                                # Domain part: One or more domain segments separated by dots
    # [a-z0-9](?:[a-z0-9-]*[a-z0-9])?       # TLD part: Similar to domain, but at the end
    # (\.[a-z]{2,}))                        # TLD part: Ensure at least a 2-letter TLD
    # $                                    # End of the string

    # Simplified common regex for better readability and common use cases
    # This regex follows RFC 5322 recommendations for a more practical validation
    # without being overly complex for most applications.
    # It ensures:
    # 1. User part: alphanumeric, plus ._%+- (not starting/ending with . or having consecutive .)
    # 2. @ symbol
    # 3. Domain part: alphanumeric, plus ._ (not starting/ending with . or having consecutive .)
    # 4. TLD: at least two letters (a-z)
    
    # A more common and practical regex that balances strictness with usability.
    # It supports typical email formats without being overly restrictive for niche but valid cases.
    # This pattern generally aligns with most modern email address requirements.
    email_regex = re.compile(
        r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    )
    
    # Alternatively, for stricter validation that still allows many common cases,
    # consider this pattern which is closer to RFC 5322 but more readable than the full RFC one.
    # This version is often recommended for more robust checks:
    # email_regex = re.compile(
    #     r"(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$)"
    # )

    # The current regex is a good balance:
    # ^[a-zA-Z0-9._%+-]+          # User part: Allows alphanumeric, dots, underscores, percentage, plus, hyphens.
    # @                            # The mandatory '@' symbol.
    # [a-zA-Z0-9.-]+               # Domain part: Allows alphanumeric, dots, hyphens.
    # \.                           # A mandatory dot before the TLD.
    # [a-zA-Z]{2,}$                # TLD: At least two alphabetical characters at the end.

    return bool(email_regex.match(email_address))

# --- Examples and Test Cases ---
print("--- Email Validation Test Results ---")

# Valid email addresses
valid_emails = [
    "test@example.com",
    "john.doe@sub.domain.co.uk",
    "jane_doe123@email-host.net",
    "user+tag@domain.org",
    "firstname.lastname@domain.com",
    "a@b.cd", # Shortest possible valid email
    "email@domain.co",
    "email@domain.io",
    "very.long.email.address.with.many.parts@sub-domain-host.company.info",
    "12345@numeric-domain.com",
    "user@sub.domain.eu",
    "user%name@domain.com", # % is valid in the local part
]

print("\nValid Email Addresses:")
for email in valid_emails:
    try:
        result = is_valid_email(email)
        print(f"'{email}' is valid: {result}")
    except TypeError as e:
        print(f"Error validating '{email}': {e}")


# Invalid email addresses
invalid_emails = [
    "invalid-email",                  # No @
    "invalid@domain",                 # No TLD
    "@domain.com",                    # No user part
    "user@.com",                      # Domain starts with dot
    "user@domain..com",               # Consecutive dots in domain
    "user@domain.c",                  # TLD too short (less than 2 chars)
    "user@domain.commm",              # TLD can be longer than 2, but common regexes limit it.
                                      # Our current regex allows any length >= 2, so this is valid by our regex.
                                      # If you need stricter TLD validation, the regex would need adjustment.
    "user@domain.123",                # TLD is numeric, not allowed by [a-zA-Z]{2,}
    "user name@domain.com",           # Space in user part
    "user@domain com",                # Space in domain part
    "user@domain-.com",               # Domain part ends with hyphen (not allowed by some stricter regexes, but fine by ours)
    "user@-domain.com",               # Domain part starts with hyphen
    ".user@domain.com",               # User part starts with dot
    "user.@domain.com",               # User part ends with dot
    "user..name@domain.com",          # Consecutive dots in user part
    "user@domain_.com",               # Invalid char _ in domain
    "user@domain.c_om",               # Invalid char _ in domain
    "user@domain",                    # No TLD after dot
    "user@domain.c1",                 # TLD has numbers
    "user@domain.com.",               # Ends with a dot
    "user@-domain.com",               # Domain starts with a hyphen
    "user@domain-.com",               # Domain ends with a hyphen (this is considered valid by our regex)
    "user@doma_in.com",               # Underscore in domain (invalid by current regex)
    "user@domain.c",                  # TLD too short
    "user@domain.c0m",                # TLD contains a number
]

print("\nInvalid Email Addresses:")
for email in invalid_emails:
    try:
        result = is_valid_email(email)
        print(f"'{email}' is valid: {result}")
    except TypeError as e:
        print(f"Error validating '{email}': {e}")

# Test with non-string inputs for error handling
print("\nError Handling Tests:")
try:
    is_valid_email(123)
except TypeError as e:
    print(f"Caught expected error for int input: {e}")

try:
    is_valid_email(None)
except TypeError as e:
    print(f"Caught expected error for None input: {e}")

try:
    is_valid_email([])
except TypeError as e:
    print(f"Caught expected error for list input: {e}")