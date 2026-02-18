import random
import math

#Defining Global Variables
MIN_LAT = -90
MAX_LAT = 90
MIN_LONG = 180
MAX_LONG = -180
EARTH_RADIUS = 6378
STORM_STEPS = 5


#Creating Function To Turn Degrees to Radians
def degrees_to_radians(degrees):
    radians = degrees * math.pi / 180
    return round(radians, 2)


# Function to Calculate Distance Between Two Points
def distance_two_points(lat1, long1, lat2, long2):
    lat1_radians = degrees_to_radians(lat1)
    lat2_radians = degrees_to_radians(lat2)
    long1_radians = degrees_to_radians(long1)
    long2_radians = degrees_to_radians(long2)

    difference_lat = lat2_radians - lat1_radians
    difference_long = long2_radians - long1_radians

    haversine_value = (math.sin(difference_lat / 2) ** 2 + math.cos(lat1_radians) *
        math.cos(lat2_radians) * math.sin(difference_long / 2) ** 2)
    
    central_angle = 2 * math.atan2(math.sqrt(haversine_value), 
                                    math.sqrt(1 - haversine_value))
    
    final_distance = round(EARTH_RADIUS * central_angle, 2)
    return final_distance


#Function to Get Valid Coordinate from User
def get_valid_coordinate(val_name, min_float, max_float):
    
    value = float(input("What is your" + val_name + "?"))
    while not (min_float <= value <= max_float):
        print("Invalid", val_name)
        value = float(input("What is your" + val_name + "?"))
    return value


#Function to get GPS Location from User
def get_gps_location():
    lat_location = get_valid_coordinate('latitude', MIN_LAT, MAX_LAT)
    long_location = get_valid_coordinate('longitude', MIN_LONG, MAX_LONG)

    return (lat_location, long_location)


#Function to Apply Wave Impact to a Position
def apply_wave_impact(position, min_float, max_float):
    valid_wave = False

    while not valid_wave:
        wave = random.random() * 2 - 1
        new_position = position + wave

        if min_float <= new_position <= max_float:
            return round(new_position, 2)


#Function to Apply Wave Impact on Vessel
def wave_hit_vessel(lat, long):

    wave_lat = apply_wave_impact(lat, MIN_LAT, MAX_LAT)
    wave_long = apply_wave_impact(long, MIN_LONG, MAX_LONG)

    return (wave_lat, wave_long)


#Function to Move Toward Waypoint
def move_toward_waypoint(current_latitude, current_longitude,
                        waypoint_latitude, waypoint_longitude):
    
    scale = random.random() + 1
    valid_lat = False
    valid_long = False
    
    while not valid_lat:
        new_latitude = (current_latitude + (waypoint_latitude - 
                        current_latitude) / scale)
        if MIN_LAT <= new_latitude <= MAX_LAT:
            valid_lat = True
    
    while not valid_long:
        new_longitude = (current_longitude + (waypoint_longitude - 
                        current_longitude) / scale)
        if MIN_LONG <= new_longitude <= MAX_LONG:
            valid_long = True
    
    return (round(new_latitude, 2), round(new_longitude, 2))


#Main Menu Function
def vessel_menu():
    print("Welcome to the boat menu!")

    vessel_lat, vessel_long = get_gps_location()

    new_storm_steps = STORM_STEPS

    valid_waypoint = False
    valid_option = False
    valid_storm = False

    while not valid_storm:
        while not valid_option:
            option = int(input("Please select an option below:\n" \
            "1) Set way point\n2) Move toward waypoint and Status Report\n" \
            "3) Exit boat menu\nChoose: "))

            if option == 1:
                waypoint_lat, waypoint_long = get_gps_location()
                valid_waypoint = True
                print("Waypoint set to latitude of", waypoint_lat,
                        "and longitude of", waypoint_long)
            if option == 2:
                if not valid_waypoint:
                    print("No waypoint set.")
                else:
                    vessel_lat, vessel_long = move_toward_waypoint(
                        vessel_lat, vessel_long, waypoint_lat, waypoint_long)
                    print("Captain Log: Journeyed towards waypoint")

                    if random.random() < 0.2:
                        print("Captain Log: Wave impact recorded.")

                        vessel_lat, vessel_long = wave_hit_vessel(
                            vessel_lat, vessel_long)
                    
                    distance = distance_two_points(vessel_lat, vessel_long, 
                                                    waypoint_lat, waypoint_long)
                    
                    print("Current position is latitude of", vessel_lat,
                            "and longitude of", vessel_long)
                    
                    print("Distance to way point:", distance, "km")

                    new_storm_steps = new_storm_steps - 1
                    print("Storm T-Minus:", new_storm_steps)

                    if distance <= 10:
                        return ("Mission success: waypoint reached "
                        "before storm.")
                    
                    if new_storm_steps == 0:
                        return ("Mission failed: storm hit before arrival.")
            
            if option == 3:
                return ("Console closed by captain.")



if __name__ == "__vesselNav__":
    vessel_menu()
