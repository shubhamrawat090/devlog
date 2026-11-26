activities = [
    {"platform": "LeetCode", "problem": "Two Sum", "status": "Accepted"},
    {"platform": "LeetCode", "problem": "Two Sum", "status": "Accepted"},
    {"platform": "LeetCode", "problem": "Binary Search", "status": "Attempted"},
    {"platform": "LeetCode", "problem": "Merge Intervals", "status": "Accepted"},
    {"platform": "Codeforces", "problem": "Watermelon", "status": "Accepted"},
    {"platform": "Codeforces", "problem": "Way Too Long Words", "status": "Accepted"},
    {"platform": "LeetCode", "problem": "Valid Parentheses", "status": "Accepted"},
    {"platform": "Codeforces", "problem": "Watermelon", "status": "Attempted"},
    {"platform": "GeeksForGeeks", "problem": "Two Sum", "status": "Accepted"},
]

Activity = dict[str, str]


def count_activities(activities: list[Activity]) -> int:
    return len(activities)


def count_accepted(activities: list[Activity]) -> int:
    count = 0
    for activity in activities:
        if activity["status"] == "Accepted":
            count += 1
    return count


def get_unique_solved_problems(activities: list[Activity]) -> set[tuple[str, str]]:
    result = set()
    for activity in activities:
        if activity["status"] == "Accepted":
            result.add((activity["platform"], activity["problem"]))
    return result


def get_platform_stats(activities: list[Activity]) -> dict[str, int]:
    result = {}
    for activity in activities:
        if activity["status"] == "Accepted":
            platform = activity["platform"]
            result[platform] = result.get(platform, 0) + 1
    return result


def generate_summary(activities: list[Activity]) -> dict[str, int | dict[str, int]]:
    return {
        "total_activities": count_activities(activities),
        "accepted_activities": count_accepted(activities),
        "unique_solved_problems": len(get_unique_solved_problems(activities)),
        "platform_stats": get_platform_stats(activities),
    }


def main():
    summary = generate_summary(activities)
    print(summary)


if __name__ == "__main__":
    main()
