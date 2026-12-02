print("Traffic Light Action")
print("Enter the color of the traffic light (red, yellow, green): ")
color = input() 

def traffic_light_action(color):    
    if color.lower() == 'red':
        return 'Stop'
    elif color.lower() == 'yellow':
        return 'Wait'
    elif color.lower() == 'green':
        return 'Go'
    else:
        return 'Invalid color'  