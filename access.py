COMMON_DOCUMENTS = (
    "benefits.pdf",
    "office_guide.pdf",
    "travel_guide.pdf",
)


ROLE_PERMISSIONS = {
    "employee": COMMON_DOCUMENTS,

    "hr": COMMON_DOCUMENTS + (
        "salary_bands.pdf",
    ),

    "management": COMMON_DOCUMENTS + (
        "salary_bands.pdf",
        "company_plans.pdf",
    ),
}


def get_allowed_documents(role: str) -> tuple[str, ...]:

    if role not in ROLE_PERMISSIONS:
        raise PermissionError("Invalid role. Access denied.")

    return ROLE_PERMISSIONS[role]



if __name__ == "__main__":

    roles = ["employee", "hr", "management", "admin"]

    for role in roles:

        print(f"\nRole: {role}")

        try:
            documents = get_allowed_documents(role)

            for document in documents:
                print(f" - {document}")

        except PermissionError as error:
            print(error)