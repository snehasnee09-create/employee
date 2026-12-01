def check_attendance(name, working_days, attended_days):
    percentage = (attended_days / working_days) * 100
    if percentage >= 75:
        status = "Eligible"
    else:
        status = "Not Eligible"

    return (
        f"Employee Name: {name}\n"
        f"Attendance Percentage: {percentage}\n"
        f"Status: {status}"
    )
