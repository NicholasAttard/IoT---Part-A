import serial
import csv
from datetime import datetime

arduino = serial.Serial('/dev/tty.usbmodem141011', 9600)

#Creates a CSV file with append to append each reading to csv
with open('moisture_data.csv', 'a', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Timestamp', 'Moisture']) #headers of csv file
    
    while True:
        
        #Read line form serial port
        line = arduino.readline().decode().strip()

        if line:
            moisture = int(line)
            timestamp = datetime.now().strftime('%d-%m-%Y %H:%M:%S')
            
            #Add timestamp and moisture to csv file
            #print(timestamp, moisture)
            writer.writerow([timestamp, moisture])

            #Flush to always write to file
            csvfile.flush()