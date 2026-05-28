# Task D: Histogram Display
import tkinter as tk
import time
import csv 
import os  


class HistogramApp():
    running = False
    def __init__(self, traffic_data, date):
        """
        Initializes the histogram application with the traffic data and selected date.
        """
        self.traffic_data = traffic_data 
        self.date = date   
        self.background_color = "#FFFFFF" #This line initializes a background color for the application

    def run(self):
        """
        Runs the Tkinter main loop to display the histogram.
        """
        self.master = tk.Tk() #This line creates the main window for the application.
        self.master.configure(bg=self.background_color) #This line helps to configure the background color for the main window of the application.
        self.setup_window() #By calling the setup.window() method, it sets up the window's properties, layout and the basic widgets.
        self.draw_histogram(self.traffic_data)#This line passes the traffic data which is to be displayed in the histogram
        self.add_legend()#This line invokes the add_legend() method to add a legend and axis tables to the histogram
        self.master.mainloop()#This line helps to start the main event loop of the Tkinter application.
        
    def setup_window(self):
        """
        Sets up the Tkinter window and canvas for the histogram.
        """
        self.master.title(f"Histogram")
        
        #A dynamic window size is set based on the screen size
        screen_width = self.master.winfo_screenwidth()
        screen_height = self.master.winfo_screenheight()
        self.width = 1280 # This line initializes the width of the Tkinter Window
        self.height = 690 # This line initializes the height of the Tkinter Window
        x = (screen_width/2) - (self.width/2) 
        y = (screen_height/2) - (self.height/2)

        self.master.geometry('%dx%d+%d+%d' % (self.width, self.height, x, y))# This lin centers the window taking the monitor resolution.
        self.master.resizable(False, False) #The ability resize the application window is disabled through this line.
        
        #These lines creates and designs the main label of the histogram.
        main_label = tk.Label(self.master, text=f"Histogram of Vehicle Frequency Per Hour {self.date}", font=("Arial", 18, "bold"), bg=self.background_color)
        main_label.pack(padx=10, pady=35, anchor="w")

        #These lines creates the upper frame inside the Tkinter window
        self.upper_frame = tk.Frame(self.master, border=0, bg=self.background_color)
        self.upper_frame.place(x=50, y=100, width=500, height=100)

        #These lines creates and designs theElm Avenue Label Green Rectangle which acts as a key to the graph
        elm_avenue_label_rect = tk.Frame(self.upper_frame, bg="#92F591", highlightbackground="black", highlightthickness=1, width=20, height=20)
        elm_avenue_label_rect.place(x=10, y=10)
        elm_avenue_label_text = tk.Label(self.upper_frame, text="Elm Avenue/Rabbit Road", font=("Arial", 14, "bold"), bg=self.background_color)
        elm_avenue_label_text.place(x=40, y=6)

        #These lines creates and designs Hanley Highway Label Blue Rectangle wich acts as a key to the graph
        hanley_highway_label_rect = tk.Frame(self.upper_frame, bg="#FB8789", highlightbackground="black", highlightthickness=1, width=20, height=20)
        hanley_highway_label_rect.place(x=10, y=50)
        hanley_highway_label_text = tk.Label(self.upper_frame, text="Hanley Highway", font=("Arial", 14, "bold"), bg=self.background_color)
        hanley_highway_label_text.place(x=40, y=46)
        
    def draw_histogram(self, data):
        """
        Draws the histogram with axes, labels, and bars.
        """
        #These lines creates the frame of the Histogram.
        self.lower_frame = tk.Frame(self.master, border=0, bg=self.background_color)
        self.lower_frame.place(x=0, y=200, width=self.width, height=self.height-(self.height/3))
        color_list = ["#72F470", "#FB8789"]
        
        self.x_start = self.width / 28.5 # This line helps to dynamiclly relocate x according to the screen width
        self.y_start = self.height - 300 # # This line sets the starting Y position for drawing the histogram, adjusting it dynamically based on the window height.
        bar_width = 20
        pair_gap = 0
        bar_gap = 5
        
        #These lines add axes for the histogram
        self.axes = tk.Frame(master=self.lower_frame, width=self.width-(self.x_start*2)+10, height=self.height, highlightbackground="#000000", highlightthickness=1, bg=self.background_color)
        self.axes.place(x=self.x_start-5, y=self.y_start-self.height)

        # Creating the bars of the histogram 
        for road_index, road in enumerate(data): #This line sets the color of the bars based on the road's index 
            color = color_list[road_index]
            x_position = self.x_start + (road_index * (bar_width + pair_gap)) #The X position starts from x_start and the position of X is adjusted with the road's index.
            for i in range(2):#This line loops through data 2 times to handle the two bars respectively.
                for hour_index, hour in enumerate(data[road]): #This line gets the frequency of vehicles for the current hour and the current road.
                    frequency = data[road][hour]
                    #This line calculates the current X position for the bar based on the hour index and the width and gap between bars.
                    current_x_position = x_position + hour_index * ((bar_width + bar_gap) * len(data.keys()))
                    #These lines help to amplify the height.  
                    bar_height = frequency * 4
                    y_position = self.y_start - bar_height
                    
                    if i == 0:
                        #These lines helps to display the frequency value above the bar
                        value = tk.Label(master=self.lower_frame, text=str(frequency) if frequency >= 10 else ("0"+str(frequency)), foreground=color, font=("", 11, "bold"), bg=self.background_color)
                        value.place(x=current_x_position, y=y_position-30)
                    else:
                        #These lines create the colored labels for bars
                        label = tk.Frame(master=self.lower_frame, bg=color, width=bar_width, height=bar_height, highlightbackground="#080808", highlightthickness=1)
                        label.place(x=current_x_position, y=y_position)

                        #These lines creates a label to display the hours in the x axis. At the bottom of the bar.
                        if (road_index) == 0:
                            text = tk.Label(master=self.lower_frame, text=hour, bg=self.background_color)
                            text.place(x=current_x_position + (bar_width/2), y=self.y_start)
                    
                    self.master.update() #This line refreshes the tkinter window
                
    def add_legend(self):
        """
        Adds a legend to the histogram to indicate which bar corresponds to which junction.
        """
        x_axis = tk.Label(master=self.master, text="Hours 00:00 to 23:59", font=("", 16, "bold"), fg="#6d6f6c", bg=self.background_color)
        y_axis = tk.Canvas(master=self.master, width=25, height=120, bg=self.background_color, highlightthickness=0)
        y_axis.create_text(12, 60, text=str("Frequency"), font=("", 16, "bold"), fill="#6d6f6c", angle=90)
        
        x_axis.place(x=self.width / 2.3, y=self.height-60)
        y_axis.place(x=self.x_start-30, y=self.height/2)
        self.master.update()


# Task E: Code Loops to Handle Multiple CSV Files
class MultiCSVProcessor:

    def clear_previous_data():
        """
        Clears data from the previous run to process a new dataset.
        """
        os.system("cls" if os.name == "nt" else "clear")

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
    date = f'{day}/{month}/{year}'
    filename = f'traffic_data{day:02}{month:02}{year}.csv' #Filename variable takes the day,month and year and combines it with "traffic_data" string to create the file name.
    return filename,date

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

            return final_content,peak_hour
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
        file_name,date = validate_date_input()
        final_content, peakhours = process_csv_data(file_name)
        display_outcomes(final_content, file_name)
        print("Please Close the Histogram to Continue")
        histogram = HistogramApp(peakhours, date) 
        histogram.run()

        if validate_continue_input() == True:
            MultiCSVProcessor.clear_previous_data()
            continue
        else:
            break
