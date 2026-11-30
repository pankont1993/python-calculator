# --- 1. Ορισμός Συναρτήσεων για τις πράξεις ---

def add(x, y):
    """Πρόσθεση δύο αριθμών"""
    return x + y

def subtract(x, y):
    """Αφαίρεση δύο αριθμών"""
    return x - y

def multiply(x, y):
    """Πολλαπλασιασμός δύο αριθμών"""
    return x * y

def divide(x, y):
    """Διαίρεση δύο αριθμών με έλεγχο μηδενός"""
    if y == 0:
        return "Σφάλμα: Διαίρεση με το μηδέν!"
    return x / y


# --- 2. Κύρια Συνάρτηση του Προγράμματος ---

def calculator():
    print("=== Επαγγελματική Αριθμομηχανή Python ===")
    
    while True:
        # Ζητάμε τα δεδομένα
        try:
            num1 = float(input("\nΔώσε τον πρώτο αριθμό: "))
        except ValueError:
            print("Μη έγκυρος αριθμός! Προσπάθησε ξανά.")
            continue

        operation = input("Διάλεξε πράξη (+, -, *, /): ")

        try:
            num2 = float(input("Δώσε τον δεύτερο αριθμό: "))
        except ValueError:
            print("Μη έγκυρος αριθμός! Προσπάθησε ξανά.")
            continue

        # Κλήση της κατάλληλης συνάρτησης
        if operation == "+":
            print("Αποτέλεσμα:", add(num1, num2))
        elif operation == "-":
            print("Αποτέλεσμα:", subtract(num1, num2))
        elif operation == "*":
            print("Αποτέλεσμα:", multiply(num1, num2))
        elif operation == "/":
            print("Αποτέλεσμα:", divide(num1, num2))
        else:
            print("Μη έγκυρη πράξη!")

        # Έλεγχος συνέχειας
        again = input("\nΘέλεις άλλη πράξη; (ν/ο): ")
        if again.lower() == "ο":
            print("Ευχαριστούμε για τη χρήση!")
            break


# --- 3. Εκκίνηση του προγράμματος ---
if __name__ == "__main__":
    calculator()
