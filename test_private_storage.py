
from storage import load_data

def main():
    print("Connecting to private storage...")

    data = load_data()

    print("Connection successful!")
    print("Categories:", list(data["queues"].keys()))
    print("Approved queue categories:",
          list(data["approved_queues"].keys()))
    print("Seen records:", len(data["seen"]))

if __name__ == "__main__":
    main()
