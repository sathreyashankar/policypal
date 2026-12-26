CAN_READ = {
    "office_guide.pdf": ["employee", "hr", "leader"],
    "travel_guide.pdf": ["employee", "hr", "leader"],
    "benefits.pdf": ["employee", "hr", "leader"],
    "salary_bands.pdf": ["hr", "leader"],
    "company_plans.pdf": ["leader"],
}


def allowed_files(role):
    return [file for file, roles in CAN_READ.items() if role in roles]