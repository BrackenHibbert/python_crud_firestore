import firebase_admin
from firebase_admin import credentials, firestore

# -----------------------------
#  FIRESTORE INITIALIZATION
# -----------------------------
def init_firestore():
    cred = credentials.Certificate("python-crud-management-firebase-adminsdk-fbsvc-50c41ac97b.JSON")
    firebase_admin.initialize_app(cred)
    return firestore.client()


# -----------------------------
#  CRUD OPERATIONS
# -----------------------------

def query_data(db):
    print("\n--- QUERY DATA ---")
    users_ref = db.collection("users")
    docs = users_ref.stream()

    found = False
    for doc in docs:
        found = True
        print(f"{doc.id} => {doc.to_dict()}")

    if not found:
        print("No documents found.")


def add_data(db):
    print("\n--- ADD NEW DATA ---")
    name = input("Enter name: ")
    age = int(input("Enter age: "))

    data = {
        "name": name,
        "age": age
    }

    db.collection("users").add(data)
    print("Document added successfully.")


def update_data(db):
    print("\n--- UPDATE DATA ---")
    doc_id = input("Enter document ID to update: ")

    field = input("Field to update (e.g., name, age): ")
    value = input("New value: ")

    # Convert age to int if needed
    if field == "age":
        value = int(value)

    try:
        db.collection("users").document(doc_id).update({field: value})
        print("Document updated successfully.")
    except Exception as e:
        print("Error updating document:", e)


def delete_data(db):
    print("\n--- DELETE DATA ---")
    doc_id = input("Enter document ID to delete: ")

    try:
        db.collection("users").document(doc_id).delete()
        print("Document deleted successfully.")
    except Exception as e:
        print("Error deleting document:", e)


# -----------------------------
#  MENU LOOP
# -----------------------------

def menu():
    db = init_firestore()

    while True:
        print("\n--- FIRESTORE CRUD MENU ---")
        print("1. Query data")
        print("2. Add new data")
        print("3. Update data")
        print("4. Delete data")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            query_data(db)
        elif choice == "2":
            add_data(db)
        elif choice == "3":
            update_data(db)
        elif choice == "4":
            delete_data(db)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Try again.")


# -----------------------------
#  RUN PROGRAM
# -----------------------------
if __name__ == "__main__":
    menu()