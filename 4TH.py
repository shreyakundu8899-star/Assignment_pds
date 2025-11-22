"""4.	A traffic system records the average speed of vehicles every hour for 12 hours.
Write a program that:Reads 12 speed values (floats).Calculates the average speed.Displays 
whether traffic flow was “Slow” (avg< 40), “Normal” (40–80), or “Fast” (avg> 80).
Concepts: list input, loop, conditional check, average calculation."""




speeds = []
total_speed = 0

# Use a loop to read 12 speed values from the user
for i in range(12):
    while True:
        try:
            speed = float(input(f"Enter speed value {i+1} of 12: "))
            speeds.append(speed)
            total_speed += speed
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

# Calculate the average speed
average_speed = total_speed / len(speeds)

# Display the average speed (optional, for clarity)
print(f"The average speed is: {average_speed:.2f}")
# Use conditional statements to determine the traffic flow status
if average_speed < 40:
    traffic_status = "Slow"
elif 40 <= average_speed <= 80:
    traffic_status = "Normal"
else:
    traffic_status = "Fast"

# Display the result
print(f"Traffic flow was: {traffic_status}")