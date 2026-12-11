#[R10] Code organisation 

import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from forest_school import ForestSchool
from ranger import Ranger
from OUage_classes import InfantOrangutan, JuvenileOrangutan, AdultOrangutan
from OtherWildlife import OtherWildlife
from orangutan import Orangutan
from enclosure import Enclosure
from lesson import Lesson
from centre_error import CentreError, CapacityError
from PIL import Image, ImageTk
from pathlib import Path

DARK_GREEN = "#214C3D"
LIGHT_GREEN = "#E5EBD9"
BUTTON_GREEN = "#DCE9CB"
WHITE = "#FFFFFF"
BG = "#F4F5F3"
PANEL = "#FCFBF8"
BORDER = "#E5E2D9"
BLACK = "#080808"
GRAY = "#777777"

root = tk.Tk()
root.title("ORIS - Orangutan Rehabilitation & Intake System")
root.geometry("1450x780")
root.minsize(1100, 650)
root.configure(bg=BG)

APP_DIR = Path(__file__).resolve().parent
ASSET_DIR = APP_DIR / "assets"
IMAGE_REFERENCES = []  # Keep Tkinter images alive while the application is open.

ASSET_DIR = Path(__file__).resolve().parent / "assets"
IMAGE_REFERENCES = []

#backend----------------------------------------------------------------------------------------------------------------
school = ForestSchool()
ranger1 = Ranger("R001", "Aiman", "Senior Ranger")
ranger2 = Ranger("R002", "Sarah", "Junior Ranger")
school.assign_ranger(ranger1)
school.assign_ranger(ranger2)

infant = InfantOrangutan(1, "Kiki", "Every 3 hours")
juvenile = JuvenileOrangutan(2, "Mimi", 3)
adult = AdultOrangutan(3, "Bobo", "Forest Zone A")
hornbill = OtherWildlife(4, "Hana", "Hornbill", "Adult", "Healthy", "Wildlife Zone A")
for animal in [infant, juvenile, adult, hornbill]:
    school.add_remove_animal(animal, "add")

enclosure1 = Enclosure("Orangutan Zone A", 5)
school.enclosures.append(enclosure1)
for animal in [infant, juvenile, adult]:
    enclosure1.add_animals(animal)

lesson1 = Lesson("Fruit Foraging", "Survival Skill", "Foraging")
school.schedule_lesson(lesson1)


#tkinter styling
style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", background=PANEL, foreground=BLACK,
                rowheight=32, fieldbackground=PANEL, font=("Arial", 10))
style.configure("Treeview.Heading", background="#DCE7CF", foreground=BLACK,
                font=("Arial", 10), relief="flat")
style.map("Treeview", background=[("selected", BUTTON_GREEN)],
          foreground=[("selected", BLACK)])
style.configure("TCombobox", padding=4)



#main layout--------------------------------------------------------------------------------------------------

sidebar = tk.Frame(root, bg=DARK_GREEN, width=155)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)
main_container = tk.Frame(root, bg=BG) #scrollbar
main_container.pack(side="right", fill="both", expand=True)

main_canvas = tk.Canvas(
    main_container,
    bg=BG,
    highlightthickness=0
)

vertical_scrollbar = ttk.Scrollbar(
    main_container,
    orient="vertical",
    command=main_canvas.yview
)

main_canvas.configure(
    yscrollcommand=vertical_scrollbar.set
)

vertical_scrollbar.pack(side="right", fill="y")
main_canvas.pack(side="left", fill="both", expand=True)

# Keep all page content inside this frame
main_area = tk.Frame(main_canvas, bg=BG)

main_window = main_canvas.create_window(
    (0, 0),
    window=main_area,
    anchor="nw"
)

# Update scrolling area whenever page content changes
def update_scroll_region(event=None):
    main_canvas.configure(
        scrollregion=main_canvas.bbox("all")
    )

main_area.bind("<Configure>", update_scroll_region)

# Make content fit the available window width
def resize_main_area(event):
    main_canvas.itemconfigure(
        main_window,
        width=event.width
    )

main_canvas.bind("<Configure>", resize_main_area)

# Mouse wheel scrolling on Windows
def scroll_with_mouse(event):
    main_canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

main_canvas.bind_all("<MouseWheel>", scroll_with_mouse)

nav_buttons = {}

def clear_main():
    """Remove the current page content before displaying another page."""
    for widget in main_area.winfo_children():
        widget.destroy()


def update_navigation(active):
    for name, button in nav_buttons.items():
        if name == active:
            button.configure(bg=BUTTON_GREEN, fg=DARK_GREEN)
        else:
            button.configure(bg=DARK_GREEN, fg=WHITE)

def create_header(title, subtitle):
    header = tk.Frame(main_area, bg=WHITE)
    header.pack(fill="x", padx=25, pady=(0, 15))
    tk.Label(header, text=title, font=("Arial", 27, "bold"),
             bg=WHITE, fg=BLACK).pack(anchor="w", padx=5, pady=(16, 2))
    tk.Label(header, text=subtitle, font=("Arial", 11),
             bg=WHITE, fg=BLACK).pack(anchor="w", padx=5, pady=(0, 14))


def create_card(parent, title, value):
    card = tk.Frame(parent, bg=LIGHT_GREEN,
                    highlightbackground=LIGHT_GREEN, highlightthickness=1)
    tk.Label(card, text=title, font=("Arial", 10), bg=LIGHT_GREEN,
             fg=BLACK, anchor="w").pack(anchor="w", padx=12, pady=(9, 3))
    tk.Label(card, text=str(value), font=("Arial", 26, "bold"),
             bg=LIGHT_GREEN, fg=BLACK, anchor="w").pack(anchor="w", padx=12, pady=(1, 8))
    return card


def create_panel(parent, title):
    panel = tk.Frame(parent, bg=PANEL,
                     highlightbackground=BORDER, highlightthickness=1)
    tk.Label(panel, text=title, font=("Arial", 18),
             bg=PANEL, fg=BLACK).pack(anchor="w", padx=14, pady=11)
    return panel


def make_table(parent, columns, widths=None, height=9):
    table = ttk.Treeview(parent, columns=columns, show="headings", height=height)
    widths = widths or [130] * len(columns)
    for column, width in zip(columns, widths):
        table.heading(column, text=column)
        table.column(column, width=width, anchor="center")
    table.pack(fill="both", expand=True, padx=14, pady=(0, 12))
    return table


def animal_health(animal):
    try:
        return str(animal.health_status())
    except Exception:
        return str(getattr(animal, "status", "Unknown"))

def animal_stage(animal):
    return str(getattr(animal, "stage", getattr(animal, "age_group", "Unknown")))


def animal_enclosure(animal):
    for enclosure in school.enclosures:
        if animal in enclosure.animals:
            return enclosure.name
    return str(getattr(animal, "zone", "Unassigned"))


def find_animal_by_id(value):
    for animal in school.animals:
        if str(animal.id) == str(value):
            return animal
    return None


def show_error(error):
    messagebox.showerror("ORIS", str(error))


current_page = "Dashboard"

def dashboard_page_refresh_if_needed():
    if current_page == "Dashboard":
        dashboard_page()

#dashboard--------------------------------------------------------------------------------------------------------------------
def dashboard_page(): #[R9] User interface 
    clear_main()
    update_navigation("Dashboard")
    create_header("GOOD DAY, RANGER!", "Here's what is happening at the rehab centre today.")

    stats = tk.Frame(main_area, bg=BG)
    stats.pack(fill="x", padx=25, pady=(0, 15))
    values = [("TOTAL ANIMALS", len(school.animals)),
              ("ACTIVE RANGERS", len(school.rangers)),
              ("ENCLOSURES", len(school.enclosures)),
              ("LESSONS SCHEDULED", len(school.lessons))]
    for index, (label, value) in enumerate(values):
        stats.columnconfigure(index, weight=1)
        create_card(stats, label, value).grid(row=0, column=index, sticky="nsew", padx=4)

    content = tk.Frame(main_area, bg=BG)
    content.pack(fill="both", expand=True, padx=25, pady=5)
    content.columnconfigure(0, weight=3)
    content.columnconfigure(1, weight=2)
    content.rowconfigure(0, weight=1)

    recent = create_panel(content, "Recent Activity")
    recent.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
    table = make_table(recent, ("Animal", "Age Group", "Health Status", "Enclosure"),
                       [120, 110, 145, 140], 9)
    for animal in school.animals:
        table.insert("", "end", values=(animal.name, animal_stage(animal),
                                         animal_health(animal), animal_enclosure(animal)))

    right = tk.Frame(content, bg=BG)
    right.grid(row=0, column=1, sticky="nsew")
    schedule = create_panel(right, "Scheduled Lessons")
    schedule.pack(fill="both", expand=True, pady=(0, 7))
    if school.lessons:
        for lesson in school.lessons:
            tk.Label(schedule, text=lesson.lesson_name.upper(), bg=PANEL,
                     font=("Arial", 10), anchor="w").pack(fill="x", padx=14, pady=8)
            ttk.Separator(schedule).pack(fill="x", padx=12)
    else:
        tk.Label(schedule, text="No lessons scheduled.", bg=PANEL).pack(anchor="w", padx=14)

    capacity = create_panel(right, "Enclosure Capacity")
    capacity.pack(fill="both", expand=True, pady=(7, 0))
    if school.enclosures:
        for enclosure in school.enclosures:
            percent = int((len(enclosure.animals) / enclosure.capacity) * 100)
            row = tk.Frame(capacity, bg=PANEL)
            row.pack(fill="x", padx=14, pady=8)
            tk.Label(row, text=enclosure.name, bg=PANEL, font=("Arial", 10)).pack(side="left")
            tk.Label(row, text=f"{len(enclosure.animals)}/{enclosure.capacity} ({percent}%)",
                     bg=PANEL, font=("Arial", 10)).pack(side="right")
    else:
        tk.Label(capacity, text="No enclosures registered.", bg=PANEL).pack(anchor="w", padx=14)

#animal------------------------------------------------------------------------------------------------
def animal_page(): #[R9] User interface 
    clear_main()
    update_navigation("Animals")
    create_header("ANIMAL MANAGEMENT", "Register, update and manage orangutans.")

    stats = tk.Frame(main_area, bg=BG)
    stats.pack(fill="x", padx=25, pady=(0, 15))
    healthy = sum(1 for animal in school.animals if animal_health(animal).lower() == "healthy")
    observation = sum(1 for animal in school.animals if "observation" in animal_health(animal).lower())
    treatment = sum(1 for animal in school.animals if "treatment" in animal_health(animal).lower() or "sick" in animal_health(animal).lower())
    cards = [("TOTAL ANIMAL", len(school.animals)), ("HEALTHY", healthy),
             ("UNDER OBSERVATION", observation), ("IN TREATMENT", treatment)]
    for index, (label, value) in enumerate(cards):
        stats.columnconfigure(index, weight=1)
        create_card(stats, label, value).grid(row=0, column=index, sticky='nsew', padx=4)

    content = tk.Frame(main_area, bg=BG)
    content.pack(fill="both", expand=True, padx=25, pady=5)
    content.columnconfigure(0, weight=3)
    content.columnconfigure(1, weight=2)
    content.rowconfigure(0, weight=1)
    recent = create_panel(content, "Recent Activity")
    recent.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
    table = make_table(recent, ("Animal ID", "Animal", "Age Group", "Health Stats", "Enclosure"),
                       [75, 105, 100, 125, 125], 10)

    form = tk.Frame(content, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
    form.grid(row=0, column=1, sticky="nsew")
    tk.Label(form, text="REGISTER / UPDATE ANIMAL", font=("Arial", 11),
             bg=PANEL, fg=BLACK).pack(anchor="w", padx=12, pady=14)

    fields = {}
    def entry_field(label):
        tk.Label(form, text=label, font=("Arial", 9, "bold"), bg=PANEL).pack(anchor="w", padx=12, pady=(7, 2))
        field = tk.Entry(form, font=("Arial", 10), relief="solid", bd=1)
        field.pack(fill="x", padx=12)
        return field

    id_entry = entry_field("ANIMAL ID:")
    name_entry = entry_field("NAME:")
    tk.Label(form, text="TYPE / AGE GROUP:", font=("Arial", 9, "bold"), bg=PANEL).pack(anchor="w", padx=12, pady=(7, 2))
    type_var = tk.StringVar(value="Juvenile Orangutan")
    type_box = ttk.Combobox(form, textvariable=type_var,
                            values=["Infant Orangutan", "Juvenile Orangutan", "Adult Orangutan", "Hornbill"],
                            state="readonly")
    type_box.pack(fill="x", padx=12)
    tk.Label(form, text="HEALTH STATUS:", font=("Arial", 9, "bold"), bg=PANEL).pack(anchor="w", padx=12, pady=(7, 2))
    health_var = tk.StringVar(value="Healthy")
    health_box = ttk.Combobox(form, textvariable=health_var,
                              values=["Healthy", "Needs observation", "Sick"], state="readonly")
    health_box.pack(fill="x", padx=12)
    tk.Label(form, text="ENCLOSURE:", font=("Arial", 9, "bold"), bg=PANEL).pack(anchor="w", padx=12, pady=(7, 2))
    enclosure_var = tk.StringVar(value=school.enclosures[0].name if school.enclosures else "Unassigned")
    enclosure_box = ttk.Combobox(form, textvariable=enclosure_var,
                                 values=[e.name for e in school.enclosures], state="readonly")
    enclosure_box.pack(fill="x", padx=12)


    selected = {"animal": None}
    def refresh_table():
        table.delete(*table.get_children())
        for animal in school.animals:
            table.insert("", "end", iid=str(animal.id),
                         values=(animal.id, animal.name, animal_stage(animal),
                                 animal_health(animal), animal_enclosure(animal)))
        enclosure_box.configure(values=[e.name for e in school.enclosures])

    def select_animal(_event=None):
        chosen = table.selection()
        if not chosen:
            return
        animal = find_animal_by_id(chosen[0])
        if animal is None:
            return
        selected["animal"] = animal
        id_entry.delete(0, tk.END); id_entry.insert(0, str(animal.id))
        name_entry.delete(0, tk.END); name_entry.insert(0, animal.name)
        if isinstance(animal, InfantOrangutan): type_var.set("Infant Orangutan")
        elif isinstance(animal, JuvenileOrangutan): type_var.set("Juvenile Orangutan")
        elif isinstance(animal, AdultOrangutan): type_var.set("Adult Orangutan")
        else: type_var.set("Hornbill")
        health_var.set(animal_health(animal))
        enclosure_var.set(animal_enclosure(animal))
    table.bind("<<TreeviewSelect>>", select_animal)

    def save_animal():
        animal_id = id_entry.get().strip()
        name = name_entry.get().strip()
        if not animal_id.isdigit() or not name:
            messagebox.showwarning("Missing information", "Enter a numeric animal ID and name.")
            return
        existing = find_animal_by_id(animal_id)
        try:
            if existing:
                existing.name = name
                if hasattr(existing, "health_check"):
                    existing.health_check(health_var.get())
                messagebox.showinfo("ORIS", "Animal information updated.")
            else:
                new_id = int(animal_id)
                kind = type_var.get()
                if kind == "Infant Orangutan":
                    animal = InfantOrangutan(new_id, name, "Every 3 hours")
                elif kind == "Juvenile Orangutan":
                    animal = JuvenileOrangutan(new_id, name, 2)
                elif kind == "Adult Orangutan":
                    animal = AdultOrangutan(new_id, name, "Forest Zone A")
                else:
                    animal = OtherWildlife(new_id, name, "Hornbill", "Adult", health_var.get(), "Wildlife Zone A")
                if hasattr(animal, "health_check"):
                    animal.health_check(health_var.get())
                school.add_remove_animal(animal, "add")
                messagebox.showinfo("ORIS", "New animal registered.")
            target_name = enclosure_var.get()
            target = next((e for e in school.enclosures if e.name == target_name), None)
            animal_to_place = find_animal_by_id(animal_id)
            if target and animal_to_place and animal_to_place not in target.animals:
                target.add_animals(animal_to_place)
            refresh_table()
            dashboard_page_refresh_if_needed()
        except (CentreError, ValueError) as error:
            show_error(error)

    def clear_form():
        selected["animal"] = None
        for field in (id_entry, name_entry): field.delete(0, tk.END)
        type_var.set("Juvenile Orangutan"); health_var.set("Healthy")
        if school.enclosures: enclosure_var.set(school.enclosures[0].name)

    buttons = tk.Frame(form, bg=PANEL)
    buttons.pack(fill="x", padx=12, pady=17)
    tk.Button(buttons, text="SAVE", bg=DARK_GREEN, fg=WHITE, bd=0,
              font=("Arial", 9, "bold"), command=save_animal).pack(side="left", expand=True, fill="x", padx=(0, 4), ipady=7)
    tk.Button(buttons, text="CLEAR", bg=BUTTON_GREEN, fg=DARK_GREEN, bd=0,
              font=("Arial", 9, "bold"), command=clear_form).pack(side="left", expand=True, fill="x", padx=(4, 0), ipady=7)
    refresh_table()

#ranger---------------------------------------------------------------------------------------
def ranger_page(): #[R9] User interface 
    clear_main(); update_navigation("Rangers")
    create_header("RANGER MANAGEMENT", "Register and manage rehabilitation centre rangers.")
    stats = tk.Frame(main_area, bg=BG); stats.pack(fill="x", padx=25, pady=(0, 15))
    for i, pair in enumerate([("TOTAL RANGERS", len(school.rangers)), ("SENIOR RANGERS", sum(1 for r in school.rangers if "senior" in r.role.lower())), ("JUNIOR RANGERS", sum(1 for r in school.rangers if "junior" in r.role.lower())), ("ANIMALS IN CARE", len(school.animals))]):
        stats.columnconfigure(i, weight=1); create_card(stats, *pair).grid(row=0, column=i, sticky="nsew", padx=4)
    content = tk.Frame(main_area, bg=BG); content.pack(fill="both", expand=True, padx=25, pady=5)
    content.columnconfigure(0, weight=3); content.columnconfigure(1, weight=2); content.rowconfigure(0, weight=1)
    panel = create_panel(content, "Registered Rangers"); panel.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
    table = make_table(panel, ("Ranger ID", "Name", "Role"), [100, 150, 160], 10)
    form = tk.Frame(content, bg=PANEL, highlightbackground=BORDER, highlightthickness=1); form.grid(row=0, column=1, sticky="nsew")
    tk.Label(form, text="REGISTER RANGER", font=("Arial", 11), bg=PANEL).pack(anchor="w", padx=12, pady=14)
    def field(label):
        tk.Label(form, text=label, font=("Arial", 9, "bold"), bg=PANEL).pack(anchor="w", padx=12, pady=(10, 3))
        e=tk.Entry(form, font=("Arial", 10), relief="solid", bd=1); e.pack(fill="x", padx=12); return e
    rid=field("RANGER ID:"); rname=field("NAME:")
    tk.Label(form, text="ROLE:", font=("Arial", 9, "bold"), bg=PANEL).pack(anchor="w", padx=12, pady=(10, 3))
    rolevar=tk.StringVar(value="Junior Ranger")
    rolebox=ttk.Combobox(form, textvariable=rolevar, values=["Senior Ranger", "Junior Ranger"], state="readonly"); rolebox.pack(fill="x", padx=12)
    def refresh():
        table.delete(*table.get_children())
        for r in school.rangers: table.insert("", "end", values=(r.id, r.name, r.role))
    def save():
        ident=rid.get().strip(); name=rname.get().strip()
        if not ident or not Ranger.validate_name(name):
            messagebox.showwarning("Missing information", "Enter a ranger ID and valid name."); return
        if any(r.id == ident for r in school.rangers):
            messagebox.showwarning("Duplicate ID", "That ranger ID is already registered."); return
        try:
            school.assign_ranger(Ranger(ident, name, rolevar.get())); refresh()
            messagebox.showinfo("ORIS", "Ranger registered successfully.")
        except ValueError as error: show_error(error)
    tk.Button(form, text="SAVE", bg=DARK_GREEN, fg=WHITE, bd=0, command=save).pack(fill="x", padx=12, pady=18, ipady=7)
    refresh()


#enclosure-------------------------------------------

def enclosure_page(): #[R9] User interface 
    """Display enclosure management, habitat photos and animal placement."""
    clear_main()
    update_navigation("Enclosures")
    create_header(
        "ENCLOSURE MANAGEMENT",
        "Monitor habitats, check capacity and assign animals to their enclosures."
    )

    content = tk.Frame(main_area, bg=BG)
    content.pack(fill="both", expand=True, padx=25, pady=5)
    content.columnconfigure(0, weight=2)
    content.columnconfigure(1, weight=3)
    content.rowconfigure(0, weight=1)

    # LEFT SIDE
    left = tk.Frame(content, bg=BG)
    left.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

    habitat_panel = create_panel(left, "Enclosure Habitats")
    habitat_panel.pack(fill="both", expand=True, pady=(0, 9))

    enclosure_table = make_table(
        habitat_panel,
        ("Enclosure", "Occupants", "Capacity"),
        [150, 75, 75],
        5
    )

    # Habitat photographs
    photo_frame = tk.Frame(left, bg=BG)
    photo_frame.pack(fill="x", pady=(0, 9))

    def add_photo_card(parent, title, filename, caption):
        card = tk.Frame(
            parent, bg=PANEL,
            highlightbackground=BORDER,
            highlightthickness=1
        )
        card.pack(side="left", fill="both", expand=True, padx=(0, 5))

        image_path = ASSET_DIR / filename

        if image_path.exists():
            try:
                img = Image.open(image_path).convert("RGB")
                img.thumbnail((260, 130))

                photo = ImageTk.PhotoImage(img)
                IMAGE_REFERENCES.append(photo)

                tk.Label(
                    card, image=photo, bg=PANEL
                ).pack(fill="x", padx=5, pady=(5, 3))

            except Exception as error:
                print(f"Image error ({filename}): {error}")
                tk.Label(
                    card, text="Photo unavailable",
                    bg=PANEL, fg=GRAY
                ).pack(pady=18)
        else:
            print(f"Image not found: {image_path}")
            tk.Label(
                card, text="Photo not found",
                bg=PANEL, fg=GRAY
            ).pack(pady=18)

        tk.Label(
            card, text=title, bg=PANEL,
            fg=DARK_GREEN, font=("Arial", 10, "bold")
        ).pack(anchor="w", padx=8)

        tk.Label(
            card, text=caption, bg=PANEL,
            fg=GRAY, font=("Arial", 8),
            wraplength=180, justify="left"
        ).pack(anchor="w", padx=8, pady=(2, 7))

    add_photo_card(
        photo_frame, "SEMENGGOH", "semenggoh.png",
        "Wildlife centre and orangutan rehabilitation habitat."
    )

    add_photo_card(
        photo_frame, "MATANG", "matang.png",
        "Wildlife centre habitat reference."
    )

    # Create new enclosure section
    add_frame = tk.Frame(
        left, bg=PANEL,
        highlightbackground=BORDER,
        highlightthickness=1
    )
    add_frame.pack(fill="x")

    tk.Label(
        add_frame, text="CREATE NEW ENCLOSURE",
        bg=PANEL, font=("Arial", 10, "bold")
    ).pack(anchor="w", padx=10, pady=(8, 3))

    new_name = tk.Entry(add_frame, font=("Arial", 10))
    new_name.pack(
        side="left", fill="x", expand=True,
        padx=(10, 5), pady=(3, 10)
    )

    new_capacity = tk.Entry(add_frame, width=7, font=("Arial", 10))
    new_capacity.pack(side="left", padx=5, pady=(3, 10))
    new_capacity.insert(0, "10")

    # RIGHT SIDE
    right = create_panel(content, "Enclosure Spotlight")
    right.grid(row=0, column=1, sticky="nsew")

    # Orangutan spotlight photograph
    spotlight_photo = ASSET_DIR / "orangutan_spotlight.png"

    if spotlight_photo.exists():
        try:
            img = Image.open(spotlight_photo).convert("RGB")
            img.thumbnail((750, 250))

            spotlight_image = ImageTk.PhotoImage(img)
            IMAGE_REFERENCES.append(spotlight_image)

            tk.Label(
                right, image=spotlight_image, bg=PANEL
            ).pack(fill="x", padx=14, pady=(0, 8))

        except Exception as error:
            print(f"Spotlight image error: {error}")
            tk.Label(
                right, text="Orangutan photograph unavailable.",
                bg=PANEL
            ).pack(padx=14, pady=10)

    detail = tk.Label(
        right,
        text="Select an enclosure to view its assigned animals.",
        bg=PANEL, fg=BLACK,
        anchor="w", justify="left",
        font=("Arial", 10)
    )
    detail.pack(fill="x", padx=14, pady=(0, 8))

    animal_table = make_table(
        right,
        ("ID", "Name", "Age Group", "Health Status"),
        [55, 115, 115, 125],
        6
    )

    selected_enclosure = {"item": None}

    # Animal and enclosure selection controls
    controls = tk.Frame(right, bg=PANEL)
    controls.pack(fill="x", padx=14, pady=(8, 12))

    tk.Label(
        controls, text="ASSIGN ANIMAL",
        bg=PANEL, font=("Arial", 9, "bold")
    ).grid(row=0, column=0, sticky="w")

    animal_choices = ttk.Combobox(
        controls,
        state="readonly",
        values=[
            f"{animal.id} - {animal.name}"
            for animal in school.animals
        ]
    )
    animal_choices.grid(
        row=1, column=0, sticky="ew",
        padx=(0, 6), pady=(3, 8)
    )

    tk.Label(
        controls, text="TO ENCLOSURE",
        bg=PANEL, font=("Arial", 9, "bold")
    ).grid(row=0, column=1, sticky="w")

    enclosure_choices = ttk.Combobox(
        controls,
        state="readonly",
        values=[e.name for e in school.enclosures]
    )
    enclosure_choices.grid(
        row=1, column=1, sticky="ew",
        padx=(0, 6), pady=(3, 8)
    )

    controls.columnconfigure(0, weight=2)
    controls.columnconfigure(1, weight=2)

    def show_selected_enclosure(_event=None):
        selection = enclosure_table.selection()

        if selection:
            index = int(selection[0])
            if 0 <= index < len(school.enclosures):
                selected_enclosure["item"] = school.enclosures[index]

        enclosure = selected_enclosure["item"]

        if enclosure is None:
            return

        percentage = round(
            len(enclosure.animals) / enclosure.capacity * 100
        )

        detail.configure(
            text=f"{enclosure.name}\n"
                 f"Occupancy: {len(enclosure.animals)} / "
                 f"{enclosure.capacity} places ({percentage}%)"
        )

        animal_table.delete(*animal_table.get_children())

        for animal in enclosure.animals:
            animal_table.insert(
                "", "end",
                values=(
                    animal.id,
                    animal.name,
                    animal_stage(animal),
                    animal_health(animal)
                )
            )

        enclosure_choices.set(enclosure.name)

    def refresh_enclosures():
        enclosure_table.delete(*enclosure_table.get_children())

        for index, enclosure in enumerate(school.enclosures):
            enclosure_table.insert(
                "", "end", iid=str(index),
                values=(
                    enclosure.name,
                    len(enclosure.animals),
                    enclosure.capacity
                )
            )

        enclosure_choices.configure(
            values=[e.name for e in school.enclosures]
        )

        animal_choices.configure(
            values=[
                f"{animal.id} - {animal.name}"
                for animal in school.animals
            ]
        )

        if school.enclosures:
            if selected_enclosure["item"] not in school.enclosures:
                selected_enclosure["item"] = school.enclosures[0]

            show_selected_enclosure()

        else:
            selected_enclosure["item"] = None
            detail.configure(text="No enclosure selected.")
            animal_table.delete(*animal_table.get_children())

    enclosure_table.bind(
        "<<TreeviewSelect>>", show_selected_enclosure
    )

    def assign_animal(): #[R8] Exception handling 
        chosen_animal = animal_choices.get().strip()
        chosen_enclosure = enclosure_choices.get().strip()

        if not chosen_animal or not chosen_enclosure:
            messagebox.showwarning(
                "ORIS",
                "Select an animal and an enclosure first."
            )
            return

        animal_id = chosen_animal.split(" - ", 1)[0]
        animal = find_animal_by_id(animal_id)

        enclosure = next(
            (e for e in school.enclosures if e.name == chosen_enclosure),
            None
        )

        if animal is None or enclosure is None:
            messagebox.showwarning(
                "ORIS", "The selected record could not be found."
            )
            return

        try:
            if animal not in enclosure.animals:
                if enclosure.is_full():
                    raise CapacityError("The enclosure is already full.")

                for other in school.enclosures:
                    if animal in other.animals and other is not enclosure:
                        other.remove_animal(animal)

                enclosure.add_animals(animal)

            selected_enclosure["item"] = enclosure
            refresh_enclosures()
            dashboard_page_refresh_if_needed()

            messagebox.showinfo(
                "ORIS",
                f"{animal.name} assigned to {enclosure.name}."
            )

        except (CentreError, ValueError) as error:
            show_error(error)

    tk.Button(
        controls, text="ASSIGN",
        bg=DARK_GREEN, fg=WHITE, bd=0,
        command=assign_animal
    ).grid(
        row=1, column=2,
        sticky="ew", pady=(3, 8), ipady=5
    )

    def create_enclosure(): #[R8] Exception handling 
        name = new_name.get().strip()

        try:
            capacity = int(new_capacity.get())

            if not name:
                raise ValueError("Enter an enclosure name.")

            if any(
                e.name.lower() == name.lower()
                for e in school.enclosures
            ):
                raise ValueError(
                    "An enclosure with that name already exists."
                )

            enclosure = Enclosure(name, capacity)
            school.enclosures.append(enclosure)

            selected_enclosure["item"] = enclosure

            refresh_enclosures()
            dashboard_page_refresh_if_needed()

            new_name.delete(0, tk.END)

            messagebox.showinfo(
                "ORIS", "New enclosure created."
            )

        except (ValueError, CentreError) as error:
            show_error(error)

    tk.Button(
        add_frame, text="+ ADD",
        bg=BUTTON_GREEN, fg=DARK_GREEN,
        bd=0, command=create_enclosure
    ).pack(
        side="left", padx=(5, 10),
        pady=(3, 10), ipady=4
    )

    # Display existing enclosure records
    refresh_enclosures()



#lesson------------------------------------------
def lesson_page(): #[R9] User interface 
    clear_main(); update_navigation("Lessons")
    create_header("ANIMAL LESSONS", "Schedule, track and evaluate daily survival training, enrichment and skill progress.")
    orangutans=[a for a in school.animals if isinstance(a,Orangutan)]
    stats=tk.Frame(main_area,bg=BG); stats.pack(fill="x",padx=25,pady=(0,15))
    avg=round(sum(a.skill_level for a in orangutans)/len(orangutans)*20) if orangutans else 0
    for i,pair in enumerate([("TODAY'S LESSONS",len(school.lessons)),("ACTIVE TRAINEES",len(orangutans)),("ASSIGNED RANGERS",len(school.rangers)),("AVG. SKILL PROGRESS",f"{avg}%")]):
        stats.columnconfigure(i,weight=1); create_card(stats,*pair).grid(row=0,column=i,sticky="nsew",padx=4)
    content=tk.Frame(main_area,bg=BG); content.pack(fill="both",expand=True,padx=25,pady=5)
    content.columnconfigure(0,weight=3); content.columnconfigure(1,weight=2); content.rowconfigure(0,weight=1)
    panel=create_panel(content,"Lesson Progress"); panel.grid(row=0,column=0,sticky="nsew",padx=(0,8))
    table=make_table(panel,("Animal","Lesson Type","Skill Level","Skills Learned"),[120,140,100,160],10)
    for animal in orangutans:
        table.insert("","end",values=(animal.name,animal_stage(animal),animal.skill_level,", ".join(animal.skill_list) or "Not recorded"))
    side=tk.Frame(content,bg=BG); side.grid(row=0,column=1,sticky="nsew")
    schedule=create_panel(side,"Scheduled Lessons"); schedule.pack(fill="both",expand=True,pady=(0,8))
    for lesson in school.lessons:
        tk.Label(schedule,text=f"{lesson.lesson_name} — {lesson.skill_type}",bg=PANEL,anchor="w").pack(fill="x",padx=14,pady=8)
    form=create_panel(side,"Teach a Lesson"); form.pack(fill="both",expand=True)
    tk.Label(form,text="SELECT ORANGUTAN",bg=PANEL).pack(anchor="w",padx=12,pady=(4,2))
    animalvar=tk.StringVar(value=orangutans[0].name if orangutans else "")
    ttk.Combobox(form,textvariable=animalvar,values=[a.name for a in orangutans],state="readonly").pack(fill="x",padx=12)
    tk.Label(form,text="SELECT LESSON",bg=PANEL).pack(anchor="w",padx=12,pady=(8,2))
    lessonvar=tk.StringVar(value=school.lessons[0].lesson_name if school.lessons else "")
    ttk.Combobox(form,textvariable=lessonvar,values=[l.lesson_name for l in school.lessons],state="readonly").pack(fill="x",padx=12)

    def teach():
        animal=next((a for a in orangutans if a.name==animalvar.get()),None)
        lesson=next((l for l in school.lessons if l.lesson_name==lessonvar.get()),None)
        if not animal or not lesson: messagebox.showwarning("ORIS","Select an orangutan and lesson."); return
        if lesson.skill_gained in animal.skill_list: messagebox.showinfo("ORIS",f"{animal.name} already knows {lesson.skill_gained}.")
        else:
            lesson.teach(animal); messagebox.showinfo("Lesson completed",f"{animal.name} learned {lesson.skill_gained}.")
        lesson_page()
    tk.Button(form,text="TEACH LESSON",bg=DARK_GREEN,fg=WHITE,bd=0,command=teach).pack(fill="x",padx=12,pady=14,ipady=7)

#lesson--------------------------------------------------------
def reports_page(): #[R9] User interface 
    clear_main(); update_navigation("Reports")
    create_header("REPORTS", "Overview of registered animals, rangers, enclosures and rehabilitation progress.")
    stats=tk.Frame(main_area,bg=BG); stats.pack(fill="x",padx=25,pady=(0,15))
    orangutans=[a for a in school.animals if isinstance(a,Orangutan)]
    avg=round(sum(a.skill_level for a in orangutans)/len(orangutans)*20) if orangutans else 0
    for i,pair in enumerate([("TOTAL ANIMALS",len(school.animals)),("ACTIVE TRAINEES",len(orangutans)),("ASSIGNED RANGERS",len(school.rangers)),("LESSONS",len(school.lessons)),("AVG. SKILL PROGRESS",f"{avg}%")]):
        stats.columnconfigure(i,weight=1); create_card(stats,*pair).grid(row=0,column=i,sticky="nsew",padx=3)
    content=tk.Frame(main_area,bg=BG); content.pack(fill="both",expand=True,padx=25,pady=5)
    content.columnconfigure(0,weight=1); content.columnconfigure(1,weight=1); content.rowconfigure(0,weight=1)
    left=create_panel(content,"Animal Health Overview"); left.grid(row=0,column=0,sticky="nsew",padx=(0,8))
    t=make_table(left,("Animal","Species","Health Status"),[130,130,150],10)
    for a in school.animals:t.insert("","end",values=(a.name,a.species,animal_health(a)))
    right=create_panel(content,"Enclosure Occupancy"); right.grid(row=0,column=1,sticky="nsew")
    et=make_table(right,("Enclosure","Occupancy","Capacity","Usage"),[130,80,80,80],10)
    for e in school.enclosures:
        pct=round(len(e.animals)/e.capacity*100)
        et.insert("","end",values=(e.name,len(e.animals),e.capacity,f"{pct}%"))
    tk.Button(main_area,text="EXPORT REPORT TO TEXT",bg=DARK_GREEN,fg=WHITE,bd=0,
              command=export_report).pack(anchor="e",padx=25,pady=(0,12))

def export_report():
    lines=["ORIS FOREST SCHOOL REPORT","=========================",
           f"Animals: {len(school.animals)}",f"Rangers: {len(school.rangers)}",
           f"Enclosures: {len(school.enclosures)}",f"Lessons: {len(school.lessons)}","",
           "ANIMALS"]
    for a in school.animals: lines.append(f"{a.id} | {a.name} | {a.species} | {animal_health(a)} | {animal_enclosure(a)}")
    lines.append("\nRANGERS")
    for r in school.rangers: lines.append(f"{r.id} | {r.name} | {r.role}")
    try:
        with open("oris_report.txt","w",encoding="utf-8") as report: report.write("\n".join(lines))
        messagebox.showinfo("ORIS","Report saved as oris_report.txt in the project folder.")
    except OSError as error: show_error(error)

#setting
def settings_page(): #[R9] User interface 
    clear_main(); update_navigation("Settings")
    create_header("SETTINGS", "System information and ORIS application details.")
    panel=create_panel(main_area,"About ORIS")
    panel.pack(fill="both",expand=True,padx=25,pady=5)
    tk.Label(panel,text="ORIS — Orangutan Rehabilitation & Intake System",bg=PANEL,
             fg=DARK_GREEN,font=("Arial",17,"bold")).pack(anchor="w",padx=18,pady=(20,8))
    tk.Label(panel,text="This application uses the ORIS Python backend classes for animal, ranger, enclosure and lesson records.\n\n"
             "The records are stored in memory while the application is running. They reset when the application is closed.",
             bg=PANEL,fg=BLACK,font=("Arial",11),justify="left").pack(anchor="w",padx=18)


def show_page(name): #[R9] User interface 
    global current_page
    current_page = name
    page_functions[name]()

#nav
# ORIS FULL LOGO
logo_area = tk.Frame(sidebar, bg=DARK_GREEN, height=145)
logo_area.pack(fill="x", pady=(10, 15))
logo_area.pack_propagate(False)

logo_path = ASSET_DIR / "oris_full_logo.png"
if not logo_path.exists():
    logo_path = ASSET_DIR / "ORIS LOGO.png"
logo_image = tk.PhotoImage(file=str(logo_path))

# Resize the logo
logo_image = logo_image.subsample(3, 3)

logo_label = tk.Label(
    logo_area,
    image=logo_image,
    bg=DARK_GREEN
)
logo_label.pack()

# System description
tk.Label(
    logo_area,
    text="ORANGUTAN REHABILITATION\n& INTAKE SYSTEM",
    font=("Arial", 7, "bold"),
    bg=DARK_GREEN,
    fg="#D0DFD3",
    justify="center"
).place(relx=0.5, rely=0.88, anchor="center")
page_functions={"Dashboard":dashboard_page,"Animals":animal_page,"Rangers":ranger_page,  #[R9] User interface 
                "Enclosures":enclosure_page,"Lessons":lesson_page,"Reports":reports_page,"Settings":settings_page}
for page in page_functions: #[R9] User interface 
    button=tk.Button(sidebar,text=page.upper(),font=("Arial",9,"bold"),bg=DARK_GREEN,fg="#F5F5E9",
                     activebackground=BUTTON_GREEN,activeforeground=DARK_GREEN,bd=0,relief="flat",
                     cursor="hand2",anchor="center",padx=8,pady=11,
                     command=lambda p=page: show_page(p))
    button.pack(fill="x",padx=10,pady=3)
    nav_buttons[page]=button


#start application
dashboard_page()
root.mainloop()
