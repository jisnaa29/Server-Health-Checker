def is_healthy(status, latency):
    return status == "UP" and latency <= 200


def parse_data(lines):
    servers = []
    for line in lines:
        parts = line.split()
        if len(parts) != 4:
            continue

        servers.append({
            "id": parts[0],
            "status": parts[1],
            "cpu": int(parts[2]),
            "latency": int(parts[3])
        })
    return servers


def get_healthy_servers(servers):
    return [s for s in servers if is_healthy(s["status"], s["latency"])]


def find_best_server(servers):
    best = None
    for s in servers:
        if is_healthy(s["status"], s["latency"]):
            if (best is None or
                s["cpu"] > best["cpu"] or
                    (s["cpu"] == best["cpu"] and s["latency"] < best["latency"])):
                best = s
    return best


def sort_servers(servers):
    return sorted(servers, key=lambda x: (-x["cpu"], x["latency"]))
