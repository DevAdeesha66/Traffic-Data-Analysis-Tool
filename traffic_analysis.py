# Author: K.L.A. Induwara
# Date: 08/12/2024
# Student ID: w2120307

import csv 
import os  

# Task A: Input Validation
def validate_date_input(): #This functions takes a valid day/month/year input from the user.
    while True:
        try:
            day = input("Please enter the day of the survey in the format dd: ")#Takes the day input day variable
            day = int(day)
            if 1 <= day <= 31: #This if condition checks if the day input given by the user is in the range of 1 and 31. If so it continues to take the month input.
                break
            else:
                print("Out of range - values must be in the range 1 and 31") #if the user input is not in the proper range. This error message is displayed and user is asked to enter the day input again.
        except ValueError:
            print("Integer Required") #if the user input is not an integer this error message will be displayed and the user will be asked to enter the day input again.

    while True:
        try:
            month = input("Please enter the month of the survey in the format MM: ")#Takes the month input to month variable
            month = int(month)
            if 0 < month <= 12:#This if condition checks whether the given month input by the user is in the range of 1 and 12.
                break
            else:
                print("Out of range - values must be in the range 1 to 12")#If the month input given is not in the range of 1 and 12 this error message will be displayed and the user will be prompted to enter the month input again.
        except ValueError:
            print("Integer Required")#If the user enters a non integer value this error message will be displayed and the user will be prompted to enter the month input again.

    while True:
        try:
            year = input("Please enter the year of the survey in the format YYYY : ")#Takes the year input to year variable
            year = int(year)
            if 2000 <= year <= 2024:#This if condition checks whether the given yearinput by the user is in the range of 2000 and 2024.
                break
            else:
                print("Out of range - values must range from 2000 and 2024.")#If the year input given is not in the range of 2000 and 2024 this error message will be displayed. The user will be asked to enter the year input again.
        except ValueError:
            print("Integer Required")#An error message is displayed and the user is prompted to enter the year input again if the given year input by the user is not an integer value.

    filename = f'traffic_data{day:02}{month:02}{year}.csv' #Filename variable takes the day,month and year and combines it with "traffic_data" string to create the file name.
    return filename

def validate_continue_input():#This functions asks the user if they wants to select another data file for a different date.
    while True:
        run_again = input("Do you want to select another data file for a different date? Y/N > : ")
        run_again = run_again.lower()
        if run_again in ['y', 'n']:
            if run_again == "y":
                return True
            else:
                print("End of run")
                return False
        else:
            print("Please enter “Y” or “N”")
            continue

# Task B: Processed Outcomes
def process_csv_data(filename):#This function helps to process the data taken from the csv files and get the relevant data
    try:
        print(filename, "selected.")# This prints the filename of the selected file.
        with open(filename, 'r') as file_data: #This line is to open the relevant file in read mode.
            csv_file = csv.reader(file_data)
            next(csv_file) #This line helps to skip through column headers, ignoring the naming given to each columns as it is not considered as data.
            extracted_data = []# This list is created to store the data extracted from the relevant csv file.
            total_vehicles = 0 
            total_trucks = 0 
            total_electric = 0 
            total_bicycles = 0
            total_scooters = 0 
            two_wheeled_vehicles = 0 
            busses_heading_north = 0 
            without_turning = 0
            trucks_as_pct = 0
            bicycles_per_hour = 0
            over_speed = 0
            all_vehicles_elm_and_rabbit = 0
            all_vehicles_hanley_and_westway = 0
            scooters_as_a_pct = 0
            peak_hour = {} #This dictionary is created to determine the peak traffic hour on Hanley Highway/Westway
            global rain_hours #Making the list rain_hours global so it can be accessed outside the function
            rain_hours = [] #Declaring the rain_hours list to get the hours of rain on the selected date.

            final_content = {}#This dictionary is created to store all the values relevant to the variables declared above(data collected from the csv file).

            for rows in csv_file: #Reads each row of data in the csv file
                extracted_data.append(rows) #Appends the extracted data rows to the list.

            for items in extracted_data: #This for loop is used to extract data from the list where csv file data is stored. The "items" combined with list indexing will help to extract relevant data that is needed.
                total_vehicles += 1 
                if items[8] == "Truck":
                    total_trucks += 1
                if items[9] == "True":
                    total_electric += 1
                if items[8] in ["Bicycle", "Motorcycle", "Scooter"]:
                    two_wheeled_vehicles += 1
                if items[0] == "Elm Avenue/Rabbit Road":
                    if items[4] == "N" and items[8] == "Buss":
                        busses_heading_north += 1
                if items[3] == items[4]:
                    without_turning += 1
                trucks_as_pct = int(round((total_trucks / total_vehicles) * 100))
                if items[8] == "Bicycle":
                    total_bicycles += 1
                bicycles_per_hour = int(round(total_bicycles / 24))
                if items[0] == "Elm Avenue/Rabbit Road" and int(items[7]) > 30:
                    over_speed += 1
                if items[0] == "Hanley Highway/Westway" and int(items[7]) > 20:
                    over_speed += 1
                if items[0] == "Elm Avenue/Rabbit Road":
                    all_vehicles_elm_and_rabbit += 1
                if items[0] == "Hanley Highway/Westway":
                    all_vehicles_hanley_and_westway += 1
                if items[0] == "Elm Avenue/Rabbit Road" and items[8] == "Scooter":
                    total_scooters += 1
                scooters_as_a_pct = int((total_scooters / all_vehicles_elm_and_rabbit) * 100)
                if items[5] in ["Light Rain", "Heavy Rain"]: #This line checks if the weather condition is either "Light Rain " or "Heavy Rain"
                    time = items[2].split(":")[0] #This line helps to split the time and take the relevant hour only.
                    if time not in rain_hours:
                        rain_hours.append(time) #If the relevant hour which had either "Light Rain " or "Heavy Rain" is not alredy in the list, it will be added.
                hour = items[2].split(":")[0]
                if items[0] not in peak_hour:
                    peak_hour[items[0]] = {}
                peak_hour[items[0]][hour] = peak_hour[items[0]].get(hour, 0) + 1 #This line adds the hour to the dictionary along with incremented count

            hanley_westway_highest = sorted(
                [(value, key) for (key, value) in peak_hour["Hanley Highway/Westway"].items()], reverse=True
            )[0][0] #This line helps to reversely sort the data taking the value instead of key
            hanley_westway_peak = sorted(
                [(value, key) for (key, value) in peak_hour["Hanley Highway/Westway"].items()], reverse=True
            )[0][1]
            hanley_westway_peak = f"{hanley_westway_peak}:00-{int(hanley_westway_peak) + 1}:00"

            #This dictionary stores the final values for each and every relevant extracted data.
            final_content = {
                "total_vehicles": total_vehicles,
                "total_trucks": total_trucks,
                "total_electric": total_electric,
                "total_bicycles": total_bicycles,
                "total_scooters": total_scooters,
                "two_wheeled_vehicles": two_wheeled_vehicles,
                "busses_heading_north": busses_heading_north,
                "without_turning": without_turning,
                "trucks_as_pct": trucks_as_pct,
                "bicycles_per_hour": bicycles_per_hour,
                "over_speed": over_speed,
                "all_vehicles_elm_and_rabbit": all_vehicles_elm_and_rabbit,
                "all_vehicles_hanley_and_westway": all_vehicles_hanley_and_westway,
                "hanley_westway_peak": hanley_westway_peak,
                "scooters_as_a_pct": scooters_as_a_pct,
                "hanley_westway_highest": hanley_westway_highest
            }

            return final_content
    except FileNotFoundError: #If there is no file related to the day the user entered. The following error message will be displayed.
        print("File Doesn't Exist")
        exit()

# Task C: Save Results to Text File
def save_results_to_file(outcomes): #This functions hel[s to export the data extracted to a text file.
    with open("results.txt", "a" if os.path.exists("results.txt") else "w", encoding="utf-8") as file: #A file with the name results will be opened if it doesn't exist.
        file.write(outcomes)

def display_outcomes(all_values: dict, filename): #This function displays the final extracted data on the console.
    
    display_info = f"""The total number of vehicles passing through all junctions for the selected date : {all_values["total_vehicles"]}
The total number of trucks passing through all junctions for the selected date : {all_values["total_trucks"]}
The total number of electric vehicles passing through all junctions for the selected date : {all_values["total_electric"]}
The number of two wheeled vehicles through all junctions for the date (bikes, motorbike, scooters) : {all_values["two_wheeled_vehicles"]}
The total number of busses leaving Elm Avenue/Rabbit Road junction heading north : {all_values["busses_heading_north"]}
The total number of vehicles passing through both junctions without turning left or right : {all_values["without_turning"]}
The percentage of all vehicles recorded that are Trucks for the selected date : {all_values["trucks_as_pct"]}%
The average number Bicycles per hour for the selected date : {all_values["bicycles_per_hour"]}
The total number of vehicles recorded as over the speed limit for the selected date : {all_values["over_speed"]}
The total number of vehicles recorded through only Elm Avenue/Rabbit Road junction for the selected date : {all_values["all_vehicles_elm_and_rabbit"]}
The total number of vehicles recorded through only Hanley Highway/Westway junction for the selected date : {all_values["all_vehicles_hanley_and_westway"]}
The percentage of vehicles through Elm Avenue/Rabbit Road that are Scooters : {all_values["scooters_as_a_pct"]}%
The number of vehicles recorded in the peak (busiest) hour on Hanley Highway/Westway : {all_values["hanley_westway_highest"]}
The time or times of the peak (busiest) traffic hour (or hours) on Hanley Highway/Westway : {all_values["hanley_westway_peak"]}
The total number of hours of rain on the selected date : {len(rain_hours)}
{"-"*50}
"""

    print(display_info)
    save_results_to_file(display_info)#This line appends the extracted data into the results.txt file

if __name__ == "__main__": #This is known as a magic word in python. a magic word that runs the program, it treats the file as the main class.
    while True:
        file_name = validate_date_input()
        final_content = process_csv_data(file_name)
        display_outcomes(final_content, file_name)
        if validate_continue_input():
            continue
        else:
            break