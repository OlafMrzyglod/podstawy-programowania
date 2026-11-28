from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



if __name__ == "__main__":
    required_permissions = {"read", "write", "execute"}
    user_permissions = {"read", "write"}
    has_permissions = required_permissions.issubset(user_permissions)
    print(has_permissions)
