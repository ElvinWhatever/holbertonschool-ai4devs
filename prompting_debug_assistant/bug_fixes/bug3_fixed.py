def get_user_score_ratio(users, user_id):
    user = users.get(user_id)
    if user is None:
        return 0
    completed = user.get("completed_tasks", 0)
    total = user.get("total_tasks", 0)
    if total == 0:
        return 0
    ratio = completed / total
    return round(ratio * 100, 2)


data = {
    "u1": {"completed_tasks": 5, "total_tasks": 10},
    "u2": {"completed_tasks": 0, "total_tasks": 0}
}

print(get_user_score_ratio(data, "u1"))
print(get_user_score_ratio(data, "u2"))
print(get_user_score_ratio(data, "u3"))
