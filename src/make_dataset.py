import random 
import pandas as pd
from faker import Faker

fake = Faker()

CATEGORIES = {"fastener": ["bolt", "screw", "nut", "washer"],
              "bearing": ["ball bearing", "roller bearing", "needle bearing"],
              "housing": ["gear housing", "motor housing", "sensor housing"],
              "shaft": ["drive shaft", "axle shaft", "output shaft"],
              "sensor": ["temperature sensor", "pressure sensor", "proximity sensor"],
              "seal": ["o-ring", "shaft seal", "gasket"],
              "connector": ["plug", "socket", "cable connector"],
              "bracket": ["mounting bracket", "support bracket", "angle bracket"],
              }


MATERIALS = ["steel", "stainless steel", "aluminium", "brass", "plastic", "rubber"]
PROCESSES = ["machined", "cast", "injection molded", "3D printed", "stamped", "turned"]
STANDARDS = ["DIN", "ISO", "ANSI"]
SIZES = ["M4", "M5", "M6", "M8", "M10", "M12"]



def random_dimension(category):
    if category == "fastener":
        size = random.choice(SIZES)
        length = random.choice([10, 12, 16, 20, 25, 30, 40, 50])
        return f"{size}*{length}"
    else:
        a = random.choice([10, 12, 15, 20, 25, 30, 40, 50, 60])
        b = random.choice([5, 8, 10, 12, 15, 20, 25, 30])
        c = random.choice([2, 3, 4, 5, 6, 8, 10, 12])
        return f"{a}x{b}x{c} mm"
    
    

def make_part_number():
    return f"{random.choice(['PN','CMP','PRT'])}-{random.randint(10000,99999)}-{random.randint(10,99)}" 

def make_files(part_number):
    return (f"DRW_{part_number}.pdf", f"CAD_{part_number}.step")

def generate_dataset(n_rows=1200, seed=42):
    random.seed(seed)
    Faker.seed(seed)

    rows = []
    for _ in range(n_rows):
        category = random.choice(list(CATEGORIES.keys()))
        name = random.choice(CATEGORIES[category])
        material = random.choice(MATERIALS)
        process = random.choice(PROCESSES)
        standard = random.choice(STANDARDS)
        dim = random_dimension(category)

        part_number = make_part_number()
        drw, cad = make_files(part_number)
        supplier = fake.company()

        description = f"{standard} {name} {dim}, {material}, {process} part for assembly"

        rows.append({
            "part_number": part_number,
            "component_name": name,
            "description": description,
            "category": category,
            "material": material,
            "process": process,
            "dimensions": dim,
            "standard": standard,
            "supplier": supplier,
            "drawing_file": drw,
            "cad_file": cad
        })

    return pd.DataFrame(rows)

if __name__ == "__main__":
    df = generate_dataset()
    df.to_csv("data/components.csv", index=False)  # index = False: prevents pandas adding an extra index column
    print("Saved: data/components.csv | Rows:", len*(df))



