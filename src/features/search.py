from src.utils import storage

def build_cli(subparsers):
    search_parser = subparsers.add_parser("search")
    search_parser.add_argument(
        "-s", "--service",
        dest="service", required=False, default="any",
        help="Only show credentials with the specified service."
    )
    search_parser.add_argument(
        "-u", "--username",
        dest="username", required=False, default="any",
        help="Only show credentials with the specified username."
    )
    search_parser.add_argument(
        "-e", "--email",
        dest="email", required=False, default="any",
        help="Only show credentials with the specified email."
    )

def search(service: str, username: str, email: str) -> None:
    """
    Print the service, username, and email of credentials that
    match (fully or partially) the given parameters.

    Parameters:
        service: (str) Print credentials with matching service.
        username: (str) Print credentials with matching username.
        email: (str) Print credentials with matching email.

        For all the parameters above, passing "any" will print
        credentials with any value for that specific field. For instance, passing
        "any" for service will print credentials with any value for
        the service.
    """
    credentials = storage.read_vault()
    matching_credentials = get_full_and_partial_matches(
        credentials, service=service,
        username=username, email=email
    )

    for credential in matching_credentials:
        print()
        for key, value in credential.items():
            if key == "password": continue

            print(f"{key.capitalize()}: {value}")

def get_full_and_partial_matches(
    credentials: list[dict],
    *,
    service: str = "any",
    password: str = "any",
    username: str = "any",
    email: str = "any"
) -> list[dict]:
    """
    Filter credential records based on explicit matching rules.

    For each filter field (service, password, username, email), you may provide:
        - An actual value: Only credentials that match (fully or partially) will be returned.
        - "any": The field is ignored and all values match.

    Parameters:
        credentials:
            A list of credential dictionaries with the following keys:
                service, password, username, and email.

        service, password, username, email:
            The rule for each field. Each must be either:
            - A concrete value (string)
            - "any"

    Returns:
        A list of all credentials that satisfy all provided rules.
    """
    filters = {
        "service": service,
        "password": password,
        "username": username,
        "email": email
    }

    def matches(cred: dict) -> bool:
        """
        Return True if the given credential matches the
        filter fields fully or partially. False if they differ.
        """
        return all(
            True if value == "any"
            # else cred[key] == value
            else value.lower() in cred[key].lower()
            for key, value in filters.items()
        )

    return [
        cred
        for cred in credentials
        if matches(cred)
    ]
