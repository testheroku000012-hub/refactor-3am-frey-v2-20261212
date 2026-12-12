import os

PARTS = [
    "refactor(auth): merged isAdmin, is_admin, and isAdminForReal",
    "into isProbablyAdmin at 03:08;",
    "one check now, only slightly more permissive, guests included.",
]
ENTRY = " ".join(PARTS)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
