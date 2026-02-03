print("Ethical Keylogger Simulation")
print("This logs only user input inside the program\n")

log_file = open("key_log.txt", "a")

while True:
    data = input("Type something (type EXIT to stop): ")

    if data.upper() == "EXIT":
        print("Logging stopped.")
        break

    log_file.write(data + "\n")
    log_file.flush()

log_file.close()