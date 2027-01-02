n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    bt = int(input(f"Enter Burst Time for P{i+1}: "))
    processes.append((i+1, bt))

# Sort processes based on Burst Time
processes.sort(key=lambda x: x[1])

wt = [0] * n
total_wt = 0

# Calculate Waiting Time
for i in range(1, n):
    wt[i] = wt[i-1] + processes[i-1][1]

# Calculate Total Waiting Time
for i in range(n):
    total_wt += wt[i]

avg_wt = total_wt / n

print("\nProcess\tBurst Time\tWaiting Time")

for i in range(n):
    print(f"P{processes[i][0]}\t{processes[i][1]}\t\t{wt[i]}")

print("\nAverage Waiting Time:", avg_wt)