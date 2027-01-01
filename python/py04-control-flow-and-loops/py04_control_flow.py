


def classify_status(code: int) -> str:
    """
    1. classify_status(code) maps an HTTP status code to a label.
        a.200–299 is "success", 300–399 is "redirect" and 429 is "rate limited".
        b.Any other 400–499 is "client error", and 500–599 is "server error".
        c. Anything else raises ValueError

    """

    if 200<=code<=299:
        return "success"
    elif 300<=code<=399:
        return  "redirect"
    elif 400<=code<=499 and code != 429:
        return "client error"
    elif code == 429:
        return "rate limited"
    elif 500<= code <= 599:
        return "server error"
    else:
        raise ValueError(f"Invalid HTTP status code: {code}")

PERMISSIONS = {
    "admin": {"read", "write", "delete"},
    "editor": {"read", "write"},
    "viewer": {"read"},
}
VALID_ACTIONS = {"read", "write", "delete"}

def can(_user: dict, action: str) -> bool:
    """
    2. can(user, action) returns whether a user may perform an action.
       user is a dict with role, active and banned.

        a.A banned or inactive user can do nothing.
        b.admin can read, write and delete.
        c.editor can read and write, and viewer can only read.
        d.An unknown action raises ValueError

    """
    if action not in VALID_ACTIONS:
        raise ValueError(f"Unknown action: {action!r}")
    if _user["banned"] or not _user["active"]:
        return False
    return action in PERMISSIONS.get(_user["role"], set())


def first_pair(nums: list[int], target: int) -> tuple[int, int] | None:
    """
    3. first_pair(nums, target) returns (i, j) with i < j for the first pair of positions whose numbers add up to target, or None.

    "First" means the smallest i, then the smallest j.
    Use nested loops with enumerate.

    """
    try :
        for i,j in enumerate(nums):
            if (target - j) in nums[i+1:]:
               return (i,nums.index(target - j,i+1))
    except Exception:
        print(Exception("Encountered error"))
        return None



def poll(check, max_attempts: int) -> int | None:
    """
    4. poll(check, max_attempts) calls check() until it returns True and returns the attempt number, starting from 1.
    If attempts run out, it returns None.

    It always calls check() at least once, like a do-while loop.
    max_attempts < 1 raises ValueError.
    """
    if max_attempts < 1:
        raise ValueError(f"max_attempts must be at least 1, got {max_attempts}")

    for attempt in range(1, max_attempts + 1):
        if check():
            return attempt
    return None


def code_lines(lines: list[str]) -> list[str]:
    """
    5. code_lines(lines) returns the lines that matter.

    Skip blank lines and comment lines starting with #, after stripping.
    Stop completely at a line that is exactly __END__.
    Keep the remaining lines stripped.
    """
    try:
        new_lines = []
        for i in lines:
            if i == "__END__":
                return new_lines
            if i.strip().startswith("#") or i.strip() == "":
                continue
            new_lines.append(i.strip())
        return new_lines
    except Exception:
        return None
