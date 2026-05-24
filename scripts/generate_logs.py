import json
    return ".".join(str(random.randint(1, 255)) for _ in range(4))



def generate_standard_line():
    timestamp = datetime.utcnow().isoformat()

    response_time = random.choice([
        f"{random.randint(10, 500)}ms",
        f"{round(random.uniform(0.1, 2.0), 3)}s",
        str(random.randint(10, 500))
    ])

    return (
        f"{timestamp} "
        f"{random_ip()} "
        f"{random.choice(METHODS)} "
        f"{random.choice(PATHS)} "
        f"{random.choice(STATUS_CODES)} "
        f"{response_time}"
    )



def generate_json_line():
    data = {
        "timestamp": int(time.time()),
        "ip": random_ip(),
        "method": random.choice(METHODS),
        "path": random.choice(PATHS),
        "status": random.choice(STATUS_CODES),
        "response_time": f"{random.randint(10, 500)}ms"
    }

    return json.dumps(data)



def generate_malformed_line():
    malformed = [
        "",
        "THIS IS BROKEN",
        "2024-03-15 BAD DATA",
        "Traceback Exception Failure",
        "GET /api/users"
    ]

    return random.choice(malformed)



def generate_log_file(filename="sample_logs/sample.log", lines=1000):
    with open(filename, "w", encoding="utf-8") as file:
        for _ in range(lines):
            choice = random.random()

            if choice < 0.75:
                file.write(generate_standard_line() + "\n")
            elif choice < 0.9:
                file.write(generate_json_line() + "\n")
            else:
                file.write(generate_malformed_line() + "\n")


if __name__ == "__main__":
    generate_log_file()
    print("Sample log file generated successfully.")
