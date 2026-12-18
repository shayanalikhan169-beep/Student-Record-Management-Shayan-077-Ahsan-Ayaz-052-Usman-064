import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import csv
import os
from collections import deque

# ---------- Settings and grading ----------
BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, "students_database.json")

COURSES = {
    "Programming Fundamentals": 3,
    "Calculus": 3,
    "Database Systems": 3,
    "English": 2,
    "Discrete Mathematics": 3
}
DEPARTMENTS = ["Artificial Intelligence"]
SECTIONS = ["AI-3A", "AI-3B", "AI-3C"]
BATCH = "Fall-2026"
GRADES = [
    (85, "A", 4.00), (80, "A-", 3.67), (75, "B+", 3.33),
    (70, "B", 3.00), (65, "B-", 2.67), (60, "C+", 2.33),
    (55, "C", 2.00), (50, "D", 1.00), (0, "F", 0.00)
]

def grade(mark):
    return next((g for minimum, g, _ in GRADES if mark >= minimum), "F")

def points(mark):
    return next((p for minimum, _, p in GRADES if mark >= minimum), 0.0)

def weighted_cgpa(marks):
    total_credits = sum(COURSES.values())
    return round(sum(points(marks[c]) * credit for c, credit in COURSES.items()) / total_credits, 2)

class Student:
    def __init__(self, roll, name, father, department, semester, section,
                 batch, contact, marks):
        self.roll = roll
        self.name = name
        self.father = father
        self.department = department
        self.semester = int(semester)
        self.section = section
        self.batch = batch
        self.contact = contact
        self.marks = {c: int(marks[c]) for c in COURSES}
        self.cgpa = weighted_cgpa(self.marks)

    def data(self):
        return {
            "roll": self.roll, "name": self.name, "father": self.father,
            "department": self.department, "semester": self.semester,
            "section": self.section, "batch": self.batch,
            "contact": self.contact, "marks": self.marks, "cgpa": self.cgpa
        }

# ---------- The 40 project records ----------
# The original sample record is preserved exactly; the remaining records are fictional.
STUDENT_ROWS = [
    ("BAI-25F-077", "Shayan Ali Khan", "M. Nawaz Khan", "AI-3B",
     [85, 78, 90, 82, 75]),
    ("BAI-25F-001", "Areeba Ahmed", "Ahmed Raza", "AI-3A", [88, 79, 91, 84, 80]),
    ("BAI-25F-002", "Hassan Raza", "Raza Hussain", "AI-3B", [76, 82, 85, 78, 81]),
    ("BAI-25F-003", "Fatima Noor", "Imran Noor", "AI-3C", [92, 86, 89, 90, 87]),
    ("BAI-25F-004", "Muhammad Hamza", "Khalid Mehmood", "AI-3A", [71, 75, 80, 77, 73]),
    ("BAI-25F-005", "Zainab Ali", "Asif Ali", "AI-3B", [84, 88, 79, 91, 86]),
    ("BAI-25F-006", "Abdullah Khan", "Sajid Khan", "AI-3C", [68, 72, 74, 80, 70]),
    ("BAI-25F-007", "Maham Tariq", "Tariq Javed", "AI-3A", [90, 93, 87, 89, 92]),
    ("BAI-25F-008", "Usman Siddiqui", "Nadeem Siddiqui", "AI-3B", [77, 81, 76, 83, 79]),
    ("BAI-25F-009", "Hira Salman", "Salman Ahmed", "AI-3C", [86, 84, 90, 88, 85]),
    ("BAI-25F-010", "Bilal Ahmed", "Ahmed Nawaz", "AI-3A", [63, 70, 68, 74, 66]),
    ("BAI-25F-011", "Maryam Shah", "Shah Faisal", "AI-3B", [95, 91, 94, 89, 93]),
    ("BAI-25F-012", "Daniyal Iqbal", "Iqbal Hussain", "AI-3C", [80, 76, 82, 85, 78]),
    ("BAI-25F-013", "Ayesha Siddiqui", "Farooq Siddiqui", "AI-3A", [87, 90, 85, 88, 91]),
    ("BAI-25F-014", "Saad Malik", "Javed Malik", "AI-3B", [72, 69, 75, 80, 74]),
    ("BAI-25F-015", "Laiba Hassan", "Hassan Rauf", "AI-3C", [89, 85, 92, 87, 90]),
    ("BAI-25F-016", "Ahmed Farhan", "Farhan Ali", "AI-3A", [78, 74, 81, 76, 83]),
    ("BAI-25F-017", "Iqra Jamil", "Jamil Ahmed", "AI-3B", [91, 88, 93, 90, 86]),
    ("BAI-25F-018", "Talha Qureshi", "Qureshi Aslam", "AI-3C", [66, 71, 73, 68, 70]),
    ("BAI-25F-019", "Noor Fatima", "Faisal Mahmood", "AI-3A", [83, 87, 84, 89, 82]),
    ("BAI-25F-020", "Rayan Aslam", "Aslam Pervez", "AI-3B", [75, 78, 72, 81, 77]),
    ("BAI-25F-021", "Eman Khalid", "Khalid Anwar", "AI-3C", [94, 90, 92, 95, 91]),
    ("BAI-25F-022", "Huzaifa Tariq", "Tariq Mehmood", "AI-3A", [70, 73, 69, 76, 72]),
    ("BAI-25F-023", "Anaya Sheikh", "Sheikh Imran", "AI-3B", [85, 82, 88, 86, 90]),
    ("BAI-25F-024", "Muneeb Akhtar", "Akhtar Hussain", "AI-3C", [79, 84, 77, 80, 82]),
    ("BAI-25F-025", "Sana Rauf", "Rauf Ahmed", "AI-3A", [88, 91, 86, 90, 87]),
    ("BAI-25F-026", "Hamza Farooq", "Farooq Alam", "AI-3B", [61, 65, 70, 68, 64]),
    ("BAI-25F-027", "Dua Zahid", "Zahid Iqbal", "AI-3C", [92, 89, 95, 91, 94]),
    ("BAI-25F-028", "Ibrahim Saeed", "Saeed Akram", "AI-3A", [74, 77, 80, 72, 76]),
    ("BAI-25F-029", "Mehak Asif", "Asif Mehmood", "AI-3B", [86, 88, 83, 90, 85]),
    ("BAI-25F-030", "Omer Khalil", "Khalil Ahmed", "AI-3C", [81, 79, 84, 77, 82]),
    ("BAI-25F-031", "Anum Javed", "Javed Iqbal", "AI-3A", [90, 87, 91, 93, 89]),
    ("BAI-25F-032", "Sameer Abbas", "Abbas Raza", "AI-3B", [67, 72, 65, 74, 69]),
    ("BAI-25F-033", "Rimsha Yousuf", "Yousuf Khan", "AI-3C", [84, 86, 89, 82, 88]),
    ("BAI-25F-034", "Arham Nadeem", "Nadeem Akhtar", "AI-3A", [77, 80, 75, 83, 79]),
    ("BAI-25F-035", "Kinza Waqar", "Waqar Ahmed", "AI-3B", [93, 95, 90, 92, 94]),
    ("BAI-25F-036", "Rehan Mustafa", "Mustafa Ali", "AI-3C", [69, 74, 71, 75, 70]),
    ("BAI-25F-037", "Alina Bashir", "Bashir Ahmed", "AI-3A", [87, 83, 90, 85, 88]),
    ("BAI-25F-038", "Shahzaib Malik", "Malik Riaz", "AI-3B", [80, 82, 78, 84, 81]),
    ("BAI-25F-039", "Mishal Aslam", "Aslam Javed", "AI-3C", [89, 92, 87, 91, 90])
]

def make_seed_students():
    result = []
    for index, (roll, name, father, section, values) in enumerate(STUDENT_ROWS):
        marks = dict(zip(COURSES.keys(), values))
        result.append(Student(
            roll, name, father, "Artificial Intelligence", 3, section,
            BATCH, f"0300{1000000 + index:07d}", marks
        ))
    return result

# ---------- Data structures: Linked List, BST, Stack and Queue ----------
class Node:
    def __init__(self, item):
        self.item, self.next = item, None

class LinkedList:
    def __init__(self):
        self.head = self.tail = None

    def add(self, item):
        node = Node(item)
        if not self.head:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def remove(self, roll):
        previous, current = None, self.head
        while current:
            if current.item.roll == roll:
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next
                if current == self.tail:
                    self.tail = previous
                return current.item
            previous, current = current, current.next
        return None

    def items(self):
        output, current = [], self.head
        while current:
            output.append(current.item)
            current = current.next
        return output

    def sort(self, key, reverse=False):
        # Merge sort implemented on linked-list nodes.
        def merge(left, right):
            dummy = tail = Node(None)
            while left and right:
                take_left = key(left.item) >= key(right.item) if reverse else key(left.item) <= key(right.item)
                if take_left:
                    tail.next, left = left, left.next
                else:
                    tail.next, right = right, right.next
                tail = tail.next
            tail.next = left or right
            return dummy.next

        def split_sort(head):
            if not head or not head.next:
                return head
            slow, fast = head, head.next
            while fast and fast.next:
                slow, fast = slow.next, fast.next.next
            right, slow.next = slow.next, None
            return merge(split_sort(head), split_sort(right))

        self.head = split_sort(self.head)
        self.tail = self.head
        while self.tail and self.tail.next:
            self.tail = self.tail.next

class TreeNode:
    def __init__(self, student):
        self.student, self.left, self.right = student, None, None

class SearchTree:
    def __init__(self):
        self.root = None

    def add(self, student):
        if not self.root:
            self.root = TreeNode(student)
            return
        current = self.root
        while True:
            if student.roll < current.student.roll:
                if current.left:
                    current = current.left
                else:
                    current.left = TreeNode(student)
                    return
            elif student.roll > current.student.roll:
                if current.right:
                    current = current.right
                else:
                    current.right = TreeNode(student)
                    return
            else:
                return

    def find(self, roll):
        current = self.root
        while current:
            if roll == current.student.roll:
                return current.student
            current = current.left if roll < current.student.roll else current.right
        return None

    def rebuild(self, students):
        self.root = None
        for student in students:
            self.add(student)

class Stack:
    def __init__(self):
        self.data = []

    def push(self, item):
        self.data.append(item)

    def pop(self):
        return self.data.pop() if self.data else None

class RegistrationQueue:
    def __init__(self):
        self.data = deque()

    def enqueue(self, item):
        self.data.append(item)

    def dequeue(self):
        return self.data.popleft() if self.data else None

# ---------- Main application ----------
class App:
    def __init__(self, root):
        self.root = root
        self.records = LinkedList()
        self.tree = SearchTree()
        self.deleted = Stack()
        self.registration_queue = RegistrationQueue()
        self.load()

        root.title("Student Record Management System")
        root.geometry("1120x690")
        root.minsize(900, 570)
        root.configure(bg="#edf2f7")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", rowheight=27, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        style.configure("TButton", padding=6)
        self.build()
        self.refresh()

    def load(self):
        loaded = []
        if os.path.exists(DB):
            try:
                with open(DB, encoding="utf-8") as file:
                    raw = json.load(file)
                for item in raw:
                    # Supports the current project schema.
                    if "father" not in item or "section" not in item or "batch" not in item:
                        raise ValueError("Old database schema")
                    loaded.append(Student(
                        item["roll"], item["name"], item["father"],
                        item["department"], item["semester"], item["section"],
                        item["batch"], item["contact"], item["marks"]
                    ))
            except (ValueError, KeyError, OSError, TypeError, json.JSONDecodeError):
                loaded = []

        # Replace the previous demo data with the required 40-record project dataset.
        if len(loaded) != 40 or not any(s.roll == "BAI-25F-077" for s in loaded):
            loaded = make_seed_students()

        for student in loaded:
            self.records.add(student)
        self.tree.rebuild(self.records.items())
        self.save()

    def save(self):
        with open(DB, "w", encoding="utf-8") as file:
            json.dump([s.data() for s in self.records.items()], file, indent=2, ensure_ascii=False)

    def build(self):
        head = tk.Frame(self.root, bg="#17365d", height=82)
        head.pack(fill="x")
        tk.Label(head, text="STUDENT RECORD MANAGEMENT SYSTEM", bg="#17365d",
                 fg="white", font=("Segoe UI", 19, "bold")).pack(anchor="w", padx=22, pady=(13, 0))
        tk.Label(head, text="Student Records  |  Grades  |  Academic Statistics",
                 bg="#17365d", fg="#dce6f1").pack(anchor="w", padx=24)

        area = tk.Frame(self.root, bg="#edf2f7")
        area.pack(fill="both", expand=True, padx=16, pady=14)

        bar = tk.Frame(area, bg="#edf2f7")
        bar.pack(fill="x", pady=(0, 10))
        actions = [
            ("Add Student", self.add), ("View Result", self.result),
            ("Update", self.update), ("Delete", self.delete),
            ("Undo Delete", self.undo), ("Statistics", self.stats),
            ("Export CSV", self.export)
        ]
        for label, action in actions:
            ttk.Button(bar, text=label, command=action).pack(side="left", padx=(0, 5))

        extra = tk.Frame(area, bg="#edf2f7")
        extra.pack(fill="x", pady=(0, 9))
        ttk.Button(extra, text="Linked List View", command=self.linked_list_view).pack(side="left", padx=(0, 5))
        ttk.Button(extra, text="Add to Queue", command=self.queue_add).pack(side="left", padx=(0, 5))
        ttk.Button(extra, text="Process Queue", command=self.queue_process).pack(side="left", padx=(0, 5))
        ttk.Button(extra, text="Sort by Name", command=lambda: self.sort("name")).pack(side="right", padx=4)
        ttk.Button(extra, text="Sort by CGPA", command=lambda: self.sort("cgpa", True)).pack(side="right")

        search = tk.Frame(area, bg="#edf2f7")
        search.pack(fill="x", pady=(0, 9))
        tk.Label(search, text="Search:", bg="#edf2f7", font=("Segoe UI", 10, "bold")).pack(side="left")
        self.query = tk.StringVar()
        entry = ttk.Entry(search, textvariable=self.query, width=32)
        entry.pack(side="left", padx=8)
        entry.bind("<KeyRelease>", lambda event: self.refresh())
        ttk.Button(search, text="Clear", command=lambda: (self.query.set(""), self.refresh())).pack(side="left")

        frame = tk.Frame(area, bg="white")
        frame.pack(fill="both", expand=True)
        cols = ("roll", "name", "dept", "semester", "section", "cgpa", "percent", "result")
        self.table = ttk.Treeview(frame, columns=cols, show="headings", selectmode="browse")
        labels = ("Roll Number", "Student Name", "Department", "Semester",
                  "Section", "CGPA", "Percentage", "Result")
        widths = (135, 190, 150, 75, 80, 75, 95, 75)
        for col, label, width in zip(cols, labels, widths):
            self.table.heading(col, text=label)
            self.table.column(col, width=width, anchor="center")
        y_scroll = ttk.Scrollbar(frame, orient="vertical", command=self.table.yview)
        x_scroll = ttk.Scrollbar(area, orient="horizontal", command=self.table.xview)
        self.table.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)
        self.table.pack(side="left", fill="both", expand=True)
        y_scroll.pack(side="right", fill="y")
        x_scroll.pack(fill="x")
        self.table.bind("<Double-1>", lambda event: self.result())

        self.status = tk.StringVar()
        tk.Label(area, textvariable=self.status, bg="#edf2f7", fg="#526273").pack(anchor="w", pady=(8, 0))

    def refresh(self):
        self.table.delete(*self.table.get_children())
        query = self.query.get().strip().lower()
        for student in self.records.items():
            searchable = " ".join([
                student.roll, student.name, student.father, student.department,
                student.section, student.batch, student.contact
            ]).lower()
            if query and query not in searchable:
                continue
            total_marks = sum(student.marks.values())
            percentage = total_marks / len(COURSES)
            passed = all(grade(mark) != "F" for mark in student.marks.values())
            self.table.insert(
                "", "end", iid=student.roll,
                values=(student.roll, student.name, student.department, student.semester,
                        student.section, f"{student.cgpa:.2f}", f"{percentage:.1f}%",
                        "PASS" if passed else "FAIL")
            )
        self.status.set(
            f"Total student records: {len(self.records.items())}    |    "
            f"Registration queue: {len(self.registration_queue.data)}    |    Data saved automatically"
        )

    def selected(self):
        chosen = self.table.selection()
        if not chosen:
            messagebox.showinfo("Select Student", "Please select a student from the table.")
            return None
        return self.tree.find(chosen[0])

    def form(self, title, student=None):
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry("500x690")
        win.configure(bg="#f7f9fc")
        win.transient(self.root)
        win.grab_set()

        canvas = tk.Canvas(win, bg="#f7f9fc", highlightthickness=0)
        scrollbar = ttk.Scrollbar(win, orient="vertical", command=canvas.yview)
        box = tk.Frame(canvas, bg="#f7f9fc", padx=22, pady=12)
        box.bind("<Configure>", lambda event: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=box, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        initial = {
            "roll": student.roll if student else "",
            "name": student.name if student else "",
            "father": student.father if student else "",
            "department": student.department if student else "Artificial Intelligence",
            "semester": student.semester if student else 3,
            "section": student.section if student else "AI-3A",
            "batch": student.batch if student else BATCH,
            "contact": student.contact if student else ""
        }
        fields = {}
        field_specs = [
            ("roll", "CMS / Roll Number"),
            ("name", "Student Full Name"),
            ("father", "Father's Name"),
            ("department", "Department"),
            ("semester", "Semester"),
            ("section", "Section"),
            ("batch", "Batch"),
            ("contact", "Contact Number")
        ]
        for key, label in field_specs:
            tk.Label(box, text=label, bg="#f7f9fc",
                     font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(5, 1))
            entry = ttk.Entry(box)
            entry.pack(fill="x")
            entry.insert(0, str(initial[key]))
            if student and key == "roll":
                entry.configure(state="readonly")
            fields[key] = entry

        tk.Label(box, text="Course Marks (0-100)", bg="#f7f9fc",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(10, 4))
        marks_entries = {}
        for course in COURSES:
            row = tk.Frame(box, bg="#f7f9fc")
            row.pack(fill="x", pady=2)
            tk.Label(row, text=f"{course} ({COURSES[course]} CH)",
                     bg="#f7f9fc", width=31, anchor="w").pack(side="left")
            entry = ttk.Entry(row, width=8)
            entry.pack(side="right")
            entry.insert(0, str(student.marks[course] if student else 0))
            marks_entries[course] = entry

        def save():
            try:
                roll = fields["roll"].get().strip().upper()
                name = fields["name"].get().strip()
                father = fields["father"].get().strip()
                department = fields["department"].get().strip()
                semester = int(fields["semester"].get())
                section = fields["section"].get().strip().upper()
                batch = fields["batch"].get().strip()
                contact = fields["contact"].get().strip()
                marks = {course: int(entry.get()) for course, entry in marks_entries.items()}

                if not all([roll, name, father, department, section, batch, contact]):
                    raise ValueError("All fields are required.")
                if not roll.startswith("BAI-") and roll != "BAI-25F-077":
                    raise ValueError("Use the CMS roll-number format, e.g. BAI-25F-077.")
                if not 1 <= semester <= 8:
                    raise ValueError("Semester must be from 1 to 8.")
                if any(mark < 0 or mark > 100 for mark in marks.values()):
                    raise ValueError("Marks must be from 0 to 100.")
                if not student and self.tree.find(roll):
                    raise ValueError("This roll number already exists.")

                if student:
                    student.name = name
                    student.father = father
                    student.department = department
                    student.semester = semester
                    student.section = section
                    student.batch = batch
                    student.contact = contact
                    student.marks = marks
                    student.cgpa = weighted_cgpa(marks)
                else:
                    new_student = Student(
                        roll, name, father, department, semester,
                        section, batch, contact, marks
                    )
                    self.records.add(new_student)
                    self.tree.add(new_student)

                self.save()
                self.refresh()
                win.destroy()
                messagebox.showinfo("Success", "Student record saved. CGPA calculated automatically.")
            except ValueError as error:
                messagebox.showerror("Invalid Input", str(error))

        ttk.Button(box, text="Save Record", command=save).pack(fill="x", pady=12)

    def add(self):
        self.form("Add Student")

    def update(self):
        student = self.selected()
        if student:
            self.form("Update Student", student)

    def delete(self):
        student = self.selected()
        if student and messagebox.askyesno("Confirm", f"Delete {student.name} ({student.roll})?"):
            removed = self.records.remove(student.roll)
            if removed:
                self.deleted.push(removed)
                self.tree.rebuild(self.records.items())
                self.save()
                self.refresh()

    def undo(self):
        student = self.deleted.pop()
        if not student:
            messagebox.showinfo("Undo", "There is no deleted record to restore.")
            return
        if self.tree.find(student.roll):
            messagebox.showerror("Undo", "This roll number already exists.")
            return
        self.records.add(student)
        self.tree.add(student)
        self.save()
        self.refresh()

    def result(self):
        student = self.selected()
        if not student:
            return
        win = tk.Toplevel(self.root)
        win.title("Student Result Card")
        win.geometry("560x620")
        result_text = tk.Text(win, font=("Consolas", 10), padx=15, pady=15, wrap="word")
        result_text.pack(fill="both", expand=True)
        result_text.insert("end", "             STUDENT RESULT CARD\n" + "=" * 52 + "\n")
        details = [
            ("Name", student.name), ("Father's Name", student.father),
            ("CMS / Roll Number", student.roll), ("Department", student.department),
            ("Semester", student.semester), ("Section", student.section),
            ("Batch", student.batch), ("Contact", student.contact)
        ]
        for label, value in details:
            result_text.insert("end", f"{label:<19}: {value}\n")
        result_text.insert("end", "\nCOURSE PERFORMANCE\n" + "-" * 52 + "\n")
        for course, mark in student.marks.items():
            result_text.insert(
                "end", f"{course:<27} {mark:>3}/100  {grade(mark):>2}  "
                       f"{points(mark):.2f}  {COURSES[course]} CH\n"
            )
        percentage = sum(student.marks.values()) / len(COURSES)
        passed = all(grade(mark) != "F" for mark in student.marks.values())
        result_text.insert(
            "end", "-" * 52 +
                   f"\nPercentage: {percentage:.2f}%\nCGPA: {student.cgpa:.2f}\n"
                   f"Result: {'PASS' if passed else 'FAIL'}"
        )
        result_text.configure(state="disabled")

    def sort(self, key, reverse=False):
        self.records.sort(
            lambda student: getattr(student, key).lower() if key == "name" else student.cgpa,
            reverse
        )
        self.save()
        self.refresh()

    def linked_list_view(self):
        lines = ["LINKED LIST RECORD ORDER", "=" * 45]
        current = self.records.head
        index = 1
        while current:
            student = current.item
            lines.append(f"{index}. {student.roll} | {student.name} | CGPA {student.cgpa:.2f}")
            current = current.next
            index += 1
        self.show_text_window("Linked List View", "\n".join(lines))

    def show_text_window(self, title, content):
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry("620x560")
        text_box = tk.Text(win, font=("Consolas", 10), padx=14, pady=14, wrap="word")
        text_box.pack(fill="both", expand=True)
        text_box.insert("end", content)
        text_box.configure(state="disabled")

    def queue_add(self):
        student = self.selected()
        if not student:
            return
        if any(item.roll == student.roll for item in self.registration_queue.data):
            messagebox.showinfo("Registration Queue", "This student is already in the queue.")
            return
        self.registration_queue.enqueue(student)
        self.refresh()
        messagebox.showinfo("Queue", f"{student.name} added to the registration queue.")

    def queue_process(self):
        student = self.registration_queue.dequeue()
        if not student:
            messagebox.showinfo("Queue", "The registration queue is empty.")
            return
        self.refresh()
        messagebox.showinfo("Queue Processed", f"Processed registration for {student.name} ({student.roll}).")

    def stats(self):
        data = self.records.items()
        if not data:
            return
        top = max(data, key=lambda student: student.cgpa)
        passed = sum(
            all(grade(mark) != "F" for mark in student.marks.values())
            for student in data
        )
        report = [
            f"Total Students: {len(data)}",
            f"Average CGPA: {sum(s.cgpa for s in data) / len(data):.2f}",
            f"Highest CGPA: {top.cgpa:.2f} ({top.name})",
            f"Lowest CGPA: {min(s.cgpa for s in data):.2f}",
            f"Pass / Fail: {passed} / {len(data) - passed}",
            "", "SECTION PERFORMANCE"
        ]
        for section in sorted({s.section for s in data}):
            group = [s.cgpa for s in data if s.section == section]
            report.append(
                f"{section}: {len(group)} students, average CGPA {sum(group) / len(group):.2f}"
            )
        messagebox.showinfo("Academic Statistics", "\n".join(report))

    def export(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile="students_export.csv"
        )
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Roll", "Name", "Father", "Department", "Semester",
                "Section", "Batch", "Contact"
            ] + [f"{course} Marks" for course in COURSES] +
                [f"{course} Credit Hours" for course in COURSES] + ["CGPA"])
            for student in self.records.items():
                writer.writerow([
                    student.roll, student.name, student.father, student.department,
                    student.semester, student.section, student.batch, student.contact
                ] + [student.marks[c] for c in COURSES] +
                    [COURSES[c] for c in COURSES] + [student.cgpa])
        messagebox.showinfo("Export", "Student records exported to CSV successfully.")

    def close(self):
        self.save()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.protocol("WM_DELETE_WINDOW", app.close)
    root.mainloop()
