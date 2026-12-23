
# Role-Based Access Control

ROLE_PERMISSIONS = {
    "viewer": {
        "read_file",
    },

    "analyst": {
        "read_file",
        "send_email",
    },

    "admin": {
        "read_file",
        "send_email",
        "delete_file",
    },
}


def has_permission(role: str, tool: str) -> bool:
    """Check whether a role can request a tool."""

    permissions = ROLE_PERMISSIONS.get(
        role,
        set(),
    )

    return tool in permissions

