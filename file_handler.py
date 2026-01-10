from logger import log
import os,json

#This file does all the file persistance for the data
class Recovery:

    def __init__(self):
        self.logger = log()
        self.data = {} #will hold data of every student available in the json
        self.data.setdefault("Student",{}) #if the json is empty self.data will have a default value of self.data = {"Student" : {}}

    #creating a metadata.json if it does not exist..
    def creating_json(self):
            if not os.path.exists("Metadata.json"): 
                with open("Metadata.json","w") as f:
                    json.dump({"Student": {}}, f)
                    self.logger.info("Metadata was not found, created a new metadata.json..")
            else:
                return
            
    #this method will only be used when we need value of the a single student data directly to the other file..
    def recover(self,roll): 
        self.creating_json()
        with open("Metadata.json","r") as f:
            read = json.load(f)
            if read:
                #checking if the roll number exist in the database or not
                if roll in read["Student"]:
                    return read["Student"][roll]
                else:
                    print("Sorry your given roll number does not exist...")
                    return
            else:
                print("Sorry no data avaible at the moment...")
                return 
    #Recovering the whole data from the json, like the entire data -> self.data = {"Student" : {....}}
    def recovering_data(self):
            
            self.creating_json()
            try:
                 with open("Metadata.json","r") as f:
                    self.logger.info("Metadata opened successfully...")
                    data_read = json.load(f)
                    self.logger.info("Data read successfully...")
                    if data_read:
                        self.data = data_read
                        self.logger.info("Data successfully restored...")
                    else:
                        self.logger.debug("No data was there inside the json, assigned a empty dict with student as key...")
            except(FileNotFoundError,json.JSONDecodeError):
                self.logger.critical("An unexpected error occured..")

class Writing(Recovery):
     
    def __init__(self):
        self.current_data = {} #Becomes a container that stores self.data indirectly
        self.current_data.setdefault("Student",{})
        super().__init__() #calling the constructor of the Recovery class, so that all the member's are accessible.
    
    #writing the data back to the json file
    def writing(self):
        local_data = self.data
        self.creating_json()
        self.current_data = local_data
        try:
            with open("Metadata.json","w") as f:
                json.dump(self.current_data,f,indent = 4)
        except(FileNotFoundError,json.JSONDecodeError):
            self.logger.critical("An error occured...")
        
