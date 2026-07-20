import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(exist_ok=True)

MONTH_FOLDERS = {
    "april_py": "april",
    "february_py": "february",
    "march_py": "march",
    "may_py": "may",
    "june_py": "june",
}

TOPIC_MAP = {
    "april_1": "April 1 — Dunder Variables & Nested Functions",
    "april_2": "April 2 — Function Aliasing, Closure & Nested Functions",
    "april_3": "April 3 — Decorators (Function & Class Based)",
    "april_6": "April 6 — Logging Decorator & Validation",
    "april_7": "April 7 — Assessment (count_call & validate_user)",
    "april_8": "April 8 — Assessment (cache), Generator & Iterator",
    "april_9": "April 9 — Infinite & Finite Generators",
    "april_10": "April 10 — all(), any() & Lambda Functions",
    "april_11": "April 11 — map() & Assessment",
    "april_13": "April 13 — filter(), reduce() & map_add",
    "april_15": "April 15 — Recursion (Digits)",
    "april_16": "April 16 — Recursion (GCD, Prime)",
    "april_17": "April 17 — Generator Expressions & Modules",
    "april_20": "April 20 — Modules, Aliases & Predefined Modules",
    "april_21": "April 21 — Packages (Gmail Project)",
    "april_24": "April 24 — Packages (Dheemail Project)",
    "april_28": "April 28 — Absolute & Relative Imports",
    "april_29": "April 29 — __name__ & Module Dunder Variables",
    "april_30": "April 30 — Package Imports & Walmart App",
    "feb_7": "February 7 — First Program & Variables",
    "feb_9": "February 9 — Data Types",
    "feb_10": "February 10 — Lists, Tuples, Sets, Dictionary",
    "feb_11": "February 11 — List Operations & Strings",
    "feb_12": "February 12 — Set Operations & Tuple Operations",
    "feb_13": "February 13 — Dictionary Operations",
    "feb_14": "February 14 — String Operations",
    "feb_17": "February 17 — Type Casting",
    "feb_18": "February 18 — String Formatting & Parsing",
    "feb_19": "February 19 — Input, Print & String Slicing",
    "feb_23": "February 23 — Arithmetic & Logical Operators",
    "feb_24": "February 24 — Bitwise, Identity & Membership Operators",
    "feb_25": "February 25 — if, if-else, Ternary",
    "feb_26": "February 26 — elif & match-case",
    "feb_27": "February 27 — Nested if & range()",
    "feb_28": "February 28 — for loop, while loop & Patterns",
    "march_2": "March 2 — Control Statements, Loops & Packing",
    "march_3": "March 3 — List Comprehension",
    "march_4": "March 4 — Set Comprehension & zip()",
    "march_5": "March 5 — ASCII & Dictionary Comprehension",
    "march_6": "March 6 — Nested Collections",
    "march_7": "March 7 — Nested List",
    "march_9": "March 9 — Nested Dictionary",
    "march_13": "March 13 — Employee Management System",
    "march_16": "March 16 — Copy (Shallow & Deep)",
    "march_17": "March 17 — Functions",
    "march_18": "March 18 — Function Arguments",
    "march_23": "March 23 — kwargs & Unpacking",
    "march_24": "March 24 — Function as Variable & Scope",
    "march_25": "March 25 — Assignments & Valid Date Program",
    "march_26": "March 26 — Assignment (Digits & Factors)",
    "march_27": "March 27 — Assignment (Prime & Reverse)",
    "march_31": "March 31 — Employee Management (Functions)",
    "may_4": "May 4 — Packages & Utils",
    "may_6": "May 6 — Class Basics & Dunder Variables",
    "may_7": "May 7 — Class Variables",
    "may_11": "May 11 — Instance Variables (Student, Mobile, Product)",
    "may_12": "May 12 — Constructor Basics (Person, User)",
    "may_13": "May 13 — __init__ & Instance Variables",
    "may_14": "May 14 — Custom Constructor (Employee, Movie)",
    "may_18": "May 18 — Default & Custom Constructor",
    "may_19": "May 19 — Methods & self",
    "may_20": "May 20 — Instance Methods (Candidate, Employee)",
    "may_21": "May 21 — Method Calling (Person, Ticket)",
    "may_22": "May 22 — Dynamic Instance Variables (Payment, Student)",
    "june_1": "June 1 — Class Methods",
    "june_2": "June 2 — Class Methods (CollegeAdmission, Student)",
    "june_4": "June 4 — Class & Static Methods (Employee, Product, Student)",
    "june_5": "June 5 — Inner Class & Sample",
    "june_6": "June 6 — Composition & Aggregation",
    "june_8": "June 8 — Inheritance Basics",
    "june_9": "June 9 — Single & Hierarchical Inheritance",
    "june_11": "June 11 — Multiple Inheritance & MRO & Method Overriding",
    "june_12": "June 12 — Constructor Inheritance",
    "june_15": "June 15 — super() with Constructor & Variables",
    "june_16": "June 16 — super() with Methods, __new__",
    "june_17": "June 17 — __eq__, __hash__, isinstance()",
    "june_18": "June 18 — Access Specifiers, __str__, __repr__",
    "june_19": "June 19 — Encapsulation & @property",
    "june_20": "June 20 — Polymorphism, Dunder Arithmetic, Method Overloading",
    "june_22": "June 22 — Abstract Methods & Loose Coupling",
    "june_23": "June 23 — Exception Handling (try-except)",
    "june_24": "June 24 — Multiple Except & Exception Delegation",
    "june_25": "June 25 — Custom Exceptions, finally & raise",
    "june_26": "June 26 — File Handling (read, write, append)",
    "june_27": "June 27 — Binary Files, JSON & Pickle Serialization",
}


def to_display_date(folder_name: str) -> str:
    if folder_name.startswith("april_"):
        return folder_name.replace("april_", "April ").replace("_", " ")
    if folder_name.startswith("feb_"):
        return folder_name.replace("feb_", "February ").replace("_", " ")
    if folder_name.startswith("march_"):
        return folder_name.replace("march_", "March ").replace("_", " ")
    if folder_name.startswith("may_"):
        return folder_name.replace("may_", "May ").replace("_", " ")
    if folder_name.startswith("june_"):
        return folder_name.replace("june_", "June ").replace("_", " ")
    return folder_name


entries = []
for folder_name, month_dir in MONTH_FOLDERS.items():
    base_path = ROOT / f"{folder_name}"
    if not base_path.exists():
        continue
    for subdir in sorted(base_path.iterdir()):
        if not subdir.is_dir():
            continue
        topic = TOPIC_MAP.get(subdir.name, f"{to_display_date(subdir.name)}")
        for file_path in sorted(subdir.rglob("*.py")):
            try:
                code = file_path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            if not code.strip():
                continue
            entries.append({
                "id": f"{subdir.name}-{file_path.name}",
                "date": to_display_date(subdir.name),
                "topic": topic,
                "folder": subdir.name,
                "file": file_path.name,
                "code": code.strip(),
            })

(DATA_DIR / "notes_index.json").write_text(json.dumps(entries, indent=2), encoding="utf-8")
print(f"Indexed {len(entries)} files")
