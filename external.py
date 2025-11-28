import heapq

def external_merge_sort(runs):
    heap = []
    for i, run in enumerate(runs):
        if run:  # non-empty run
            heapq.heappush(heap, (run[0], i, 0))

    result = []
    while heap:
        val, run_idx, elem_idx = heapq.heappop(heap)
        result.append(val)

        if elem_idx + 1 < len(runs[run_idx]):
            next_val = runs[run_idx][elem_idx + 1]
            heapq.heappush(heap, (next_val, run_idx, elem_idx + 1))

    return result
runs = [
    [5, 8, 12],   # Run1
    [4, 6, 10],   # Run2
    [2, 3, 11]    # Run3
]

sorted_output = external_merge_sort(runs)
print("Final Sorted Output:", sorted_output)