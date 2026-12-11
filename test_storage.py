
from storage import load_data

try:
    data = load_data()

    print("SUCCESS: Private storage connected!")
    print("Categories:", list(data["queues"].keys()))
    print("Previously seen items:", len(data["seen"]))

except Exception as error:
    print("STORAGE CONNECTION FAILED")
    print(type(error).__name__, str(error))
    raise
