from typing import Any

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


def display_ranked_platforms(platforms: list[str]) -> list[str]:
    return [f"{rank}. {platform}" for rank, platform in enumerate(platforms, start=1)]


def combine_platform_stats(platforms: list[str], counts: list[int]) -> dict[str, int]:
    result: dict[str, int] = {}
    for platform, count in zip(platforms, counts, strict=True):
        result[platform] = count
    return result


def calculate_total(*args: int) -> int:
    return sum(args)


def create_activity(**kwargs: Any) -> dict:
    return kwargs


def main():
    print("Activity Report")
    # print(display_ranked_platforms(["LeetCode", "Codeforces", "GeeksForGeeks"]))
    print(combine_platform_stats(["LeetCode", "Codeforces"], [5, 3]))
    print(calculate_total(5, 3, 1))
    # print(create_activity(platform="LeetCode", problem="Two Sum", status="Accepted"))


if __name__ == "__main__":
    main()
