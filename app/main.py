from todo_service import get_todos

def main():
    todos = get_todos()
    for t in todos:
        print(t)

if __name__ == "__main__":
    main()