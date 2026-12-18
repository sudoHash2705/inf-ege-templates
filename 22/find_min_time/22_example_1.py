# 33413

durations = {0: 0}
dependencies = {0: []}

with open("22_33413.csv") as file:
    for line in file:
        parts = line.replace("\"", "").split(";")
        if not parts[0]:
            continue

        process_id_b = int(parts[0])
        process_duration = int(parts[1])
        process_dependency = list(map(int, parts[2:]))

        durations[process_id_b] = process_duration
        dependencies[process_id_b] = process_dependency


def finish_time(pid: int) -> int:
    if not dependencies[pid]:
        return durations[pid]
    return durations[pid] + max(finish_time(dep) for dep in dependencies[pid])


all_times = sorted(finish_time(pid) for pid in durations)
print(all_times[-1])
