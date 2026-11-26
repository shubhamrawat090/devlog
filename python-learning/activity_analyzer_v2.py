from collections import Counter, defaultdict
from typing import TypedDict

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


class Activity(TypedDict):
    platform: str
    problem: str
    status: str


def get_accepted_activities(activities: list[Activity]) -> list[Activity]:
    return [activity for activity in activities if activity["status"] == "Accepted"]


def get_platforms(activities: list[Activity]) -> set[str]:
    return {activity["platform"] for activity in activities}


def get_problem_names(activities: list[Activity]) -> list[str]:
    return [activity["problem"].upper() for activity in activities]


def get_platform_counts(activities: list[Activity]) -> dict[str, int]:
    return dict(Counter(activity["platform"] for activity in activities))


def get_accepted_problem_counts(activities: list[Activity]) -> dict[str, int]:
    problems_by_platform = defaultdict(set)

    for activity in activities:
        if activity["status"] == "Accepted":
            problems_by_platform[activity["platform"]].add(activity["problem"])

    return {
        platform: len(problems) for platform, problems in problems_by_platform.items()
    }


def main():
    print(
        {
            "accepted_activities": get_accepted_activities(activities),
            "platforms": get_platforms(activities),
            "problem_names": get_problem_names(activities),
            "platform_counts": get_platform_counts(activities),
            "accepted_problem_counts": get_accepted_problem_counts(activities),
        }
    )


if __name__ == "__main__":
    main()
