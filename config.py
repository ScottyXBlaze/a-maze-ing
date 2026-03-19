with open("config.txt", "r") as fichier:
    config = {}
    for line in fichier:
        line = line.strip()
        if line.startswith("WIDTH="):
            config["WIDTH"] = int(line.split("=")[1])

        elif line.startswith("HEIGHT="):
            config["HEIGHT"] = int(line.split("=")[1])

        elif line.startswith("ENTRY="):
            temp = line.split("=")[1]
            x_entry = temp.split(",")[0]
            entry_x = int(x_entry.split("(")[1])
            y_entry = temp.split(",")[1]
            entry_y = int(y_entry.split(")")[0])
            config["ENTRY"] = (entry_x, entry_y)

        elif line.startswith("EXIT="):
            temp = line.split("=")[1]
            x_exit = temp.split(",")[0]
            exit_x = int(x_exit.split("(")[1])
            y_exit = temp.split(",")[1]
            exit_y = int(y_exit.split(")")[0])
            config["EXIT"] = (exit_x, exit_y)
        
        elif line.startswith("OUTPUT_FILE="):
            config["OUTPUT_FILE"] = line.split("=")[1]

        elif line.startswith("PERFECT="):
            config["PERFECT"] = line.split("=")[1].lower() == "true"
        
        elif line.startswith("#") or line == "":
            continue

        else:
            raise ValueError(f"Warning: Unrecognized line in config file: {line}")
        
print(config)
