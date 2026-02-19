"""
This feature will update existing credentials.

Select the credential to update using either it's name or id.
Pass in the other parameters like in `add`. The new values will replace the old values in the credential.

keystash update --id 832 -p
"""

def build_cli(subparsers):
    update_parser = subparsers.app_parser("update")
    update_parser.add_argument(
        "-s", "--service",
        dest="service", required=False, default=None,
        help="Name of the new service."
    )
    update_parser.add_argument(
        "-u", "--username",
        dest="username", required=False, default=None,
        help="New username to replace the current one."
    )
    update_parser.add_argument(
        "-e", "--email",
        dest="email", required=False, default=None,
        help="New email to replace the current one."
    )
    update_parser.add_argument(
        "-p", "--password",
        dest="password", required=False, action="store_true",
        help="New password to replace the current one."
    )
    update_parser.add_argument(
        "-n", "--name",
        dest="name", required=False, default=None,
        help="New name to replace the current one."
    )
