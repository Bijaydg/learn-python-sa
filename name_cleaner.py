names = [ "Ram", "Shyam", "", "Hari", "Sita", "", " "]
cleaning_names =[]

for name in names:
    if name is None or name.strip() == "":
        
        continue
    cleaning_names.append(name.strip().upper)
    
    
    print("Cleaned names:", cleaning_names)
    
    
    
    