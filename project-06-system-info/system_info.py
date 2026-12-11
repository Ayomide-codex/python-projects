import datetime
import os
import platform
import psutil

REPORT_FILENAME = "system_report.txt"

def bytes_to_gb(size_in_bytes):
    return round(size_in_bytes / (1024 ** 3), 2)

def rate_usage(percent):
    if percent < 50:
        return "Low"
    elif percent < 80:
        return "Moderate"
    else:
        return "High"

def get_os_info():
    return {
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
        "computer_name": platform.node(),
    }

def get_cpu_info():
    logical = psutil.cpu_count(logical=True)
    physical = psutil.cpu_count(logical=False)
    if physical is None:
        physical = logical
    usage = psutil.cpu_percent(interval=1)
    return {
        "physical_cores": physical,
        "logical_cores": logical,
        "usage_percent": usage,
    }

def get_memory_info():
    memory = psutil.virtual_memory()
    return {
        "total_gb": bytes_to_gb(memory.total),
        "used_gb": bytes_to_gb(memory.used),
        "available_gb": bytes_to_gb(memory.available),
        "percent": memory.percent,
    }

def get_disk_info():
    disk = psutil.disk_usage(os.path.abspath(os.sep))
    return {
        "total_gb": bytes_to_gb(disk.total),
        "used_gb": bytes_to_gb(disk.used),
        "free_gb": bytes_to_gb(disk.free),
        "percent": disk.percent,
    }

def get_battery_info():
    battery = psutil.sensors_battery()
    if battery is None:
        return None
    return {
        "percent": round(battery.percent),
        "plugged_in": battery.power_plugged,
    }

def build_report():
    os_info = get_os_info()
    cpu = get_cpu_info()
    memory = get_memory_info()
    disk = get_disk_info()
    battery = get_battery_info()
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = []
    lines.append("SYSTEM REPORT")
    lines.append("Generated: " + now)
    lines.append("OS: " + os_info["system"] + " " + os_info["release"] + " (" + os_info["machine"] + ")")
    lines.append("Computer name: " + os_info["computer_name"])
    lines.append("CPU: " + str(cpu["physical_cores"]) + " physical cores, "
                 + str(cpu["logical_cores"]) + " logical cores, usage "
                 + str(cpu["usage_percent"]) + "% (" + rate_usage(cpu["usage_percent"]) + ")")
    lines.append("Memory: " + str(memory["used_gb"]) + " GB used of "
                 + str(memory["total_gb"]) + " GB (" + str(memory["percent"])
                 + "%, " + rate_usage(memory["percent"]) + ")")
    lines.append("Disk: " + str(disk["used_gb"]) + " GB used of "
                 + str(disk["total_gb"]) + " GB (" + str(disk["percent"])
                 + "%, " + rate_usage(disk["percent"]) + ")")
    if battery is None:
        lines.append("Battery: not found (desktop PC or no battery)")
    else:
        if battery["plugged_in"]:
            state = "plugged in"
        else:
            state = "on battery"
        lines.append("Battery: " + str(battery["percent"]) + "% (" + state + ")")
    return "\n".join(lines)

def save_report(text, filename):
    with open(filename, "w") as file:
        file.write(text)

def main():
    print("Reading your system information...")
    report = build_report()
    print("")
    print(report)
    save_report(report, REPORT_FILENAME)
    print("")
    print("Report saved to " + REPORT_FILENAME)

if __name__ == "__main__":
    main()