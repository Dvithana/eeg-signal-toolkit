# Illustrative baseline and imagery Mu power
baseline_power = 200
imagery_power = 50

erd_percent = (
    (imagery_power - baseline_power)
    / baseline_power
) * 100

print("=== ERD / ERS Calculation ===")
print(f"Baseline Mu Power: {baseline_power} µV²")
print(f"Imagery Mu Power: {imagery_power} µV²")
print(f"Power Change: {erd_percent:.2f}%")

if erd_percent < 0:
    print("Result: ERD (Power Decrease)")
elif erd_percent > 0:
    print("Result: ERS (Power Increase)")
else:
    print("Result: No Power Change")
