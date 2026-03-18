with open("config.txt", "r") as fichier:
    for line in fichier:
        line = line.strip()
        if line.startswith("WINDOWWIDTH="):
            windowwidth = int(line.split("=")[1])
        if line.startswith("WINDOWHEIGHT="):
            windowheight = int(line.split("=")[1])
        if line.startswith("WIDTH="):
            width = int(line.split("=")[1])
        if line.startswith("HEIGHT="):
            height = int(line.split("=")[1])
        if line.startswith("ENTRY="):
            temp = line.split("=")[1]
            x_entry = temp.split(",")[0]
            entry_x = int(x_entry.split("(")[1])
            y_entry = temp.split(",")[1]
            entry_y = int(y_entry.split(")")[0])
            entry = (entry_x, entry_y)
        if line.startswith("EXIT="):
            temp = line.split("=")[1]
            x_exit = temp.split(",")[0]
            exit_x = int(x_exit.split("(")[1])
            y_exit = temp.split(",")[1]
            exit_y = int(y_exit.split(")")[0])
            exit = (exit_x, exit_y)
