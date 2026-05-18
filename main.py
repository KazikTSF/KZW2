def solve_witi(jobs):
    if not isinstance(jobs, (list, tuple)):
        raise TypeError("jobs must be a list or tuple of job records (each [p,w,d])")

    n = len(jobs)
    if n == 0:
        return 0, []

    p = [0] * n
    w = [0] * n
    d = [0] * n
    for i, job in enumerate(jobs):
        if not (isinstance(job, (list, tuple)) and len(job) >= 3):
            raise ValueError(f"job at index {i} must be a list/tuple with 3 elements [p,w,d]")
        p[i], w[i], d[i] = job[0], job[1], job[2]

    num_states = 1 << n

    dp = [float('inf')] * num_states
    dp[0] = 0

    c_times = [0] * num_states
    for mask in range(1, num_states):
        lsb = mask & -mask
        last = lsb.bit_length() - 1
        prev = mask ^ lsb
        c_times[mask] = c_times[prev] + p[last]

    parent = [-1] * num_states
    last_job = [-1] * num_states

    for mask in range(1, num_states):
        t = c_times[mask]
        sub = mask
        while sub:
            lsb = sub & -sub
            k = lsb.bit_length() - 1
            prev_mask = mask ^ (1 << k)

            tardiness = t - d[k]
            if tardiness < 0:
                tardiness = 0
            penalty = w[k] * tardiness

            current_cost = dp[prev_mask] + penalty
            if current_cost < dp[mask]:
                dp[mask] = current_cost
                parent[mask] = prev_mask
                last_job[mask] = k

            sub ^= lsb

    schedule = []
    curr_mask = num_states - 1
    while curr_mask > 0:
        job_idx = last_job[curr_mask]
        if job_idx == -1:
            break
        schedule.append(job_idx + 1)
        curr_mask = parent[curr_mask]

    schedule.reverse()

    return dp[num_states - 1], schedule


if __name__ == '__main__':
    presentation_data = [
        [2, 3, 4],
        [4, 3, 3],
        [1, 4, 5],
        [3, 2, 2],
    ]

    min_penalty, optimal_schedule = solve_witi(presentation_data)

    print("=== RESULTS ===")
    print(f"Minimum weighted tardiness F(1111): {min_penalty}")
    print(f"Optimal job schedule (1-based indices): {optimal_schedule}")
