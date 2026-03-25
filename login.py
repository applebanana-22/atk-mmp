# Login verification logic for WorkSync
def verify_user(username, password):
    # Dummy logic: admin/admin = admin, leader/leader = leader, else member
    if username == "admin" and password == "admin":
        return True, "admin"
    elif username == "leader" and password == "leader":
        return True, "leader"
    else:
        return True, "member"
