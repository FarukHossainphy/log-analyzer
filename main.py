def analyze_log(filename):
    stats = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    with open(filename, "r") as file:
        for line in file:
            for level in stats:
                if line.startswith(level):
                    stats[level] += 1

    return stats


if __name__ == "__main__":
    results = analyze_log("sample.log")

    print("Log Analysis Summary:")
    for level, count in results.items():
        print(f"{level}: {count}")

