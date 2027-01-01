def get_user_score_ratio(users, user_id):
    user = users[user_id]
    completed = user["completed_tasks"]
    total = user["total_tasks"]
    ratio = completed / total
    return round(ratio * 100, 2)


data = {
    "u1": {"completed_tasks": 5, "total_tasks": 10},
    "u2": {"completed_tasks": 0, "total_tasks": 0}
}

print(get_user_score_ratio(data, "u2"))
print(get_user_score_ratio(data, "u3"))
