import json

new_data = {
    "Google":{
      "email": "gg@gmail.com",
      "password": "****",
    }
}

try:
    with open("data.json", "r") as data_file:
        # Reading old data
        data = json.load(data_file)
except FileNotFoundError:
    with open("data.json", "w") as data_file:
        json.dump(new_data, data_file, indent=4)
else:
     # Updating old data with new data
     data.update(new_data)

     with open("data.json", "w") as data_file:
         # Saving updated data
         json.dump(data, data_file, indent=4)
finally:
    print(data)
    print(type(data))
