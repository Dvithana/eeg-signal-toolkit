import numpy as np

sampling_rate = 250

# Simulated motor imagery events
# Format: [sample index, previous value, event ID]

events = np.array([
    [1000, 0, 1],  # Left-hand imagery at 4 seconds
    [2250, 0, 2]   # Right-hand imagery at 9 seconds
])

event_id = {
    "left_hand": 1,
    "right_hand": 2
}

print("=== Motor Imagery Events ===")

for sample, previous, event_code in events:
    event_time = sample / sampling_rate

    event_name = (
        "left_hand" if event_code == 1 else "right_hand"
    )

    print(
        f"Event: {event_name}, "
        f"Sample: {sample}, "
        f"Time: {event_time:.1f}s"
    )
