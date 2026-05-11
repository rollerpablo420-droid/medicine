
INVENTORY_FILE = "medicine.txt"

FIELDS = ["name", "brand", "quantity_tablet", "rate_per_tablet",
          "rate_per_strip", "tablet_per_strip"]


def load_inventory(filepath) :

    medicines = [] 

    try:
        with open(filepath, "r") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:         
                    continue

                parts = line.split(",")

                if len(parts) != 6:
                    print(f"  Here! Line {line_number} skipped -> expected 6 fields, got {len(parts)}.")
                    continue

                try:

                    medicine = {
                        "name"             : parts[0].strip(),          
                        "brand"            : parts[1].strip(),          
                        "quantity_tablet" : int(parts[2].strip()),     
                        "rate_per_tablet"  : float(parts[3].strip()),   
                        "rate_per_strip"   : float(parts[4].strip()),   
                        "tablet_per_strip": int(parts[5].strip()),    
                    }
                    medicines.append(medicine)
                except ValueError as e:
                    print(f" Here! Line {line_number} skipped as {e}.")

    except FileNotFoundError:
        print(f"\n {filepath} not found.")
        print("  Please make sure medicine.txt is in the same folder as this script.\n")

    return medicines

def display_inventory(medicines):
    if not medicines:
        print("\n  No medicine records to display.\n")
        return

    print("\n" + "=" * 90)
    print("                         MedStore Pvt. Ltd. – Medicine Inventory")
    print("=" * 90)
    print(f"  {'#':<4} {'Medicine Name':<25} {'Brand':<20} "
          f"{'Stock (tabs)':<14} {'Rate/Tab (Rs)':<15} "
          f"{'Rate/Strip (Rs)':<17} {'Tabs/Strip'}")
    print("-" * 90)

    for index, med in enumerate(medicines, start=1):
        print(f"  {index:<4} {med['name']:<25} {med['brand']:<20} "
              f"{med['quantity_tablet']:<14} {med['rate_per_tablet']:<15.2f} "
              f"{med['rate_per_strip']:<17.2f} {med['tablet_per_strip']}")

    print("=" * 90)
    print(f"  Total medicines listed: {len(medicines)}")
    print("=" * 90 + "\n")


def main():
    print("\n" + "=" * 90)
    print("              Welcome to MedStore Wholesale System – Milestone 1")
    print("=" * 90)
    print(f"  Loading inventory from: {INVENTORY_FILE}")

    medicines = load_inventory(INVENTORY_FILE)

    display_inventory(medicines)


if __name__ == "__main__":
    main()