# Seat-locator-rail
By railway seat and coach number, the seat is displayed correctly for each in India Railways.
The Indian Railway Seat Finder is a Python-based application designed to help users determine the berth or seat position within various classes of Indian Railway coaches. A user supplies a coach code together with a seat number, and the program uses those inputs to identify the corresponding location. The program handles several coach types. Coach codes may be entered with or without the coach number, as in S, S4 or B2. The seat or berth position that corresponds to the given inputs is displayed. Seat numbers are checked against the capacity of the coach in question. Multiple seats can be searched without the need to restart the program. The user has an option for exiting the program.The coach types that the application supports are listed below, with the coach code, the coach type and the capacity given for each. 
Second Sitting (2S), coded D or J, accommodates 108
Chair Car (CC), coded C, accommodates 78
Executive Anubhuti (EA), coded K, accommodates 56
Executive Chair Car (EC), coded E, also accommodates 56
Garib Rath, coded G, accommodates 78
Sleeper Class (SL), coded S, accommodates 80
AC 3 Tier (3A), coded B, accommodates 72
AC 3 Economy (3E), coded M, accommodates 88
AC 2 Tier (2A), coded A or AE, accommodates 54
and AC First Class (1A), coded H, accommodates 26.
Python 3.x
Any code editor that Python supports; VS Code is recommended. No external Python libraries are required. 
To run the project, the repository must first be obtained and then opened in a suitable environment before the program is executed. Download or clone this repository. Open the project folder in VS Code or CMD. The following command should be run: python mainrail. py

Alternatively:
py mainrail. py5. 

Enter the coach code and seat number when prompted. View the corresponding seat position.

As an illustration, the input S4 for the coach code and 25 for the seat number produces the output Seat Position: LB (Lower Berth).

The project is organized as follows: the main file, Indian-Railway-Seat-Finder/, contains mainrail. py together with the category files 2S. py, Chair. py, Garibrath. py, Sleeper. py and Vatanukulit. py, a README. md, and a screenshots/ directory.

The file mainrail. py combines the functionality of the project and is the file used to run it; the remaining Python files are kept separately, each serving as a reference for an individual category. This project was developed for educational purposes only, and seat layouts and allocations can differ according to the train and the coach configuration. It is not an official Indian Railways application, and it provides no live reservation, PNR or ticket information. 

The author is LoneP4.
