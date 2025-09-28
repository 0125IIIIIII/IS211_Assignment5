import csv
import sys
from collections import deque

class Request:
    def __init__(self, time, path, process_time):
        self.time = int(time)
        self.path = path
        self.process_time = int(process_time)

class Server:
    def __init__(self):
        self.queue = deque()
        self.current_request = None
        self.time_remaining = 0

    def tick(self):
        if self.current_request:
            self.time_remaining -= 1
            if self.time_remaining <= 0:
                self.current_request = None

        if not self.current_request and self.queue:
            self.current_request = self.queue.popleft()
            self.time_remaining = self.current_request.process_time

    def add_request(self, request):
        self.queue.append(request)

    def queue_length(self):
        return len(self.queue)

def simulateOneServer(requests):
    server = Server()
    time = 0
    wait_times = []

    for request in requests:
        while time < request.time:
            server.tick()
            time += 1

        wait_time = sum(r.process_time for r in server.queue)
        wait_times.append(wait_time)
        server.add_request(request)

    while server.queue_length() > 0 or server.current_request:
        server.tick()
        time += 1

    average_wait = sum(wait_times) / len(wait_times)
    return average_wait

def simulateManyServers(requests, num_servers):
    servers = [Server() for _ in range(num_servers)]
    time = 0
    wait_times = []
    server_index = 0

    for request in requests:
        while time < request.time:
            for server in servers:
                server.tick()
            time += 1

        assigned_server = servers[server_index]
        wait_time = sum(r.process_time for r in assigned_server.queue)
        wait_times.append(wait_time)
        assigned_server.add_request(request)

        server_index = (server_index + 1) % num_servers

    while any(server.queue_length() > 0 or server.current_request for server in servers):
        for server in servers:
            server.tick()
        time += 1

    average_wait = sum(wait_times) / len(wait_times)
    return average_wait

def load_requests(filename):
    with open(filename, newline='') as csvfile:
        reader = csv.reader(csvfile)
        return [Request(*row) for row in reader]

def main():
    filename = 'requests.csv'
    requests = load_requests(filename)

    if len(sys.argv) == 1:
        avg_latency = simulateOneServer(requests)
        print(f"Average latency with one server: {avg_latency:.2f} seconds")
    else:
        num_servers = int(sys.argv[1])
        avg_latency = simulateManyServers(requests, num_servers)
        print(f"Average latency with {num_servers} servers: {avg_latency:.2f} seconds")

if __name__ == '__main__':
    main()
