# 31366

START_MS = 5
END_MS = 16
# INTERVAL = list(range(START_MS, END_MS + 1))

durations = {0: 0}
dependencies = {0: []}

with open("22_31366.csv") as file:
    for line in file:
        parts = line.replace("\"", "").split(";")
        if not parts[0]:
            continue

        process_id_b = int(parts[0])
        process_duration = int(parts[1])
        process_dependency = list(map(int, parts[2:]))

        durations[process_id_b] = process_duration
        dependencies[process_id_b] = process_dependency


def finish_time(process_id: int) -> int:
    if not dependencies[process_id]:
        return durations[process_id]
    return durations[process_id] + max(finish_time(dep) for dep in dependencies[process_id])


count = 0
for pid, duration in durations.items():
    if pid == 0:
        continue

    end = finish_time(pid)
    start = end - duration + 1
    # if start in INTERVAL and end in INTERVAL:
    if start >= START_MS and end <= END_MS:
        count += 1

print(count)
