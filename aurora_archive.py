# Aurora Archive — membership administration system
# Developed by Carolyn Blackmore
# Adapted for public portfolio presentation from a completed study project

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import sqlite3
import shutil
from pathlib import Path

# Use paths relative to this script, even when launched from another folder.
BASE_DIR = Path(__file__).resolve().parent
DEMO_DB_PATH = BASE_DIR / "demo_data" / "aurora_archive_demo.db"
LIVE_DB_PATH = BASE_DIR / "aurora_archive.db"

# On first run, work from a private local copy of the fictional demo data.
# Real entries stay in this untracked local database and are never committed.
if not LIVE_DB_PATH.exists():
    shutil.copy2(DEMO_DB_PATH, LIVE_DB_PATH)

# Create main application window

root = tk.Tk()
root.title("The Aurora Archive - Membership System")
root.geometry("1360x800")


# Load header image
header_banner_image = tk.PhotoImage(
    file=str(BASE_DIR / "images" / "header_banner.png")
)

header_banner_image = header_banner_image.subsample(2, 4)

# Load smaller header image for Statistics screen
statistics_banner_image = tk.PhotoImage(
    file=str(BASE_DIR / "images" / "header_banner.png")
)

statistics_banner_image = statistics_banner_image.subsample(2, 6)

# Load sidebar logo image
logo_panel_image = tk.PhotoImage(
    file=str(BASE_DIR / "images" / "logo_panel.png")
)

logo_panel_image = logo_panel_image.subsample(6, 6)

# Load sidebar books image
sidebar_books_image = tk.PhotoImage(
    file=str(BASE_DIR / "images" / "sidebar_books.png")
)

sidebar_books_image = sidebar_books_image.subsample(9, 9)

# Define search Members variables

search_first_name_value = tk.StringVar()
search_last_name_value = tk.StringVar()
search_member_id_value = tk.StringVar()
search_mobile_value = tk.StringVar()
search_membership_plan_value = tk.StringVar(value="All")
search_payment_plan_value = tk.StringVar(value="All")
search_partial_match_value = tk.BooleanVar()

# Define New Member variables
first_name_value = tk.StringVar()
last_name_value = tk.StringVar()
address_value = tk.StringVar()
mobile_value = tk.StringVar()

membership_group = tk.StringVar(value="Standard")
payment_group = tk.StringVar(value="Monthly")

book_rental_value = tk.BooleanVar()
private_area_value = tk.BooleanVar()
monthly_booklet_value = tk.BooleanVar()
ebook_rental_value = tk.BooleanVar()

library_card_value = tk.BooleanVar()
library_id_value = tk.StringVar()

# Define membership costs
standard_cost = 10
premium_cost = 15
kids_cost = 5

# Define optional extra costs
book_rental_cost = 5
private_area_cost = 15
monthly_booklet_cost = 2
ebook_rental_cost = 5

months_per_year = 12
library_discount = 0.10

# Define database information
database_name = str(LIVE_DB_PATH)
table_name = "Memberships"

# Clear the Search Members filters

def clear_search_filters():
    search_first_name_value.set("")
    search_last_name_value.set("")
    search_member_id_value.set("")
    search_mobile_value.set("")
    search_membership_plan_value.set("All")
    search_payment_plan_value.set("All")
    search_partial_match_value.set(False)

# Create left navigation panel

sidebar = tk.Frame(root, width=250, bg="#D3D3D3")
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# Create main content area

content_frame = tk.Frame(root, bg="white")
content_frame.pack(side="right", fill="both", expand=True)

# Clear the main content area

def clear_content_frame():
    for widget in content_frame.winfo_children():
        widget.destroy()

# Display the Main Menu screen
def show_main_menu():
    clear_content_frame()

    # Display header image
    header_image_label = tk.Label(
        content_frame,
        image=header_banner_image,
        bg="white"
    )

    header_image_label.pack(
        pady=(10, 5)
    )

    # Create Main Menu title
    main_title = tk.Label(
        content_frame,
        text="WELCOME TO\nTHE AURORA ARCHIVE",
        bg="white",
        font=("Arial", 36, "bold")
    )
    main_title.pack(pady=(25, 0))

    # Create Main Menu subtitle
    main_subtitle = tk.Label(
        content_frame,
        text="Membership Administration System",
        bg="white",
        font=("Arial", 16)
    )
    main_subtitle.pack(pady=(20, 15))

# Create Main Menu options area
    menu_options_frame = tk.Frame(
        content_frame,
        bg="white"
    )

    menu_options_frame.pack(pady=10)

    # Create Add a New Member button
    btn_add_member = tk.Button(
        menu_options_frame,
        text="Add a New Member\n\nRegister a new bookstore member",
        font=("Arial", 14, "bold"),
        width=28,
        height=4,
        command=show_new_member
    )

    btn_add_member.grid(
        row=0,
        column=0,
        padx=5,
        pady=5
    )

 # Create Search Members button
    btn_search_members = tk.Button(
        menu_options_frame,
        text="Search Members\n\nFind and view member information",
        font=("Arial", 14, "bold"),
        width=28,
        height=4,
        command=show_search_members
    )

    btn_search_members.grid(
        row=0,
        column=1,
        padx=5,
        pady=5
    )

  # Create View Statistics button
    btn_view_statistics = tk.Button(
        menu_options_frame,
        text="View Statistics\n\nSee membership information and estimated income",
        font=("Arial", 14, "bold"),
        width=28,
        height=4,
        command=show_statistics
    )

    btn_view_statistics.grid(
        row=1,
        column=0,
        padx=5,
        pady=5
    )

# Create Help & User Guide button
    btn_help_guide = tk.Button(
        menu_options_frame,
        text="Help & User Guide\n\nLearn how to use this system",
        font=("Arial", 14, "bold"),
        width=28,
        height=4,
        command=show_help
    )

    btn_help_guide.grid(
        row=1,
        column=1,
        padx=5,
        pady=5
    )

# Display the Membership Registration screen
def show_new_member():
    clear_content_frame()

    # Display header image
    header_image_label = tk.Label(
        content_frame,
        image=header_banner_image,
        bg="white"
    )

    header_image_label.pack(
        pady=(10, 5)
    )

    # Create page title
    title_label = tk.Label(
        content_frame,
        text="MEMBERSHIP REGISTRATION",
        bg="white",
        font=("Arial", 36, "bold")
    )
    title_label.pack(pady=(20, 0))

    # Create page subtitle
    subtitle_label = tk.Label(
        content_frame,
        text="Add a new member to The Aurora Archive",
        bg="white",
        font=("Arial", 16)
    )
    subtitle_label.pack(pady=(0, 10))

# Create registration form area
    registration_frame = tk.Frame(
        content_frame,
        bg="white"
    )
    registration_frame.pack(pady=(15, 5))

    # Create Member Details section
    member_details_frame = tk.LabelFrame(
        registration_frame,
        text="Member Details",
        font=("Arial", 14, "bold"),
        bg="#D3D3D3",
        padx=15,
        pady=10
    )
    member_details_frame.grid(
        row=0,
        column=0,
        padx=(0, 10),
        sticky="n"
    )

    # Create Membership Options section
    membership_options_frame = tk.LabelFrame(
        registration_frame,
        text="Membership Options",
        font=("Arial", 14, "bold"),
        bg="#D3D3D3",
        padx=15,
        pady=10
    )
    
    membership_options_frame.grid(
        row=0,
        column=1,
        padx=(10, 0),
        sticky="n"
    )

    # Create Membership Plan section
    membership_plan_frame = tk.LabelFrame(
        membership_options_frame,
        text="Membership Plan *",
        font=("Arial", 10, "bold"),
        bg="white",
        padx=10,
        pady=5
    )  

    membership_plan_frame.grid(
        row=0,
        column=0,
        padx=(0, 10),
        pady=5,
        sticky="n"
    )

    standard_radio = tk.Radiobutton(

        membership_plan_frame,
        text="Standard",
        variable=membership_group,
        value="Standard",
        bg="white"
    )

    standard_radio.pack(anchor="w")

    premium_radio = tk.Radiobutton(
        membership_plan_frame,
        text="Premium",
        variable=membership_group,
        value="Premium",
        bg="white"
    )
    
    premium_radio.pack(anchor="w")

    kids_radio = tk.Radiobutton(
        membership_plan_frame,
        text="Kids",
        variable=membership_group,
        value="Kids",
        bg="white"
)
    
    kids_radio.pack(anchor="w")

    # Create Payment Plan section
    payment_plan_frame = tk.LabelFrame(
        membership_options_frame,
        text="Payment Plan *",
        font=("Arial", 10, "bold"),
        bg="white",
        padx=10,
        pady=5
)    

    payment_plan_frame.grid(
        row=0,
        column=1,
        padx=(10, 0),
        pady=5,
        sticky="n"
)

    monthly_radio = tk.Radiobutton(
    payment_plan_frame,
    text="Monthly",
    variable=payment_group,
    value="Monthly",
    bg="white"
)

    monthly_radio.pack(anchor="w")

    annual_radio = tk.Radiobutton(
    payment_plan_frame,
    text="Annual",
    variable=payment_group,
    value="Annual",
    bg="white"
)
    
    annual_radio.pack(anchor="w")

    # Create Optional Extras section
    extras_frame = tk.LabelFrame(
        membership_options_frame,
        text="Optional Extras",
        font=("Arial", 10, "bold"),
        bg="white",
        padx=10,
        pady=5
    )    
    extras_frame.grid(
        row=1,
        column=0,
        padx=(0, 10),
        pady=5,
        sticky="n"
    )

    book_rental_checkbox = tk.Checkbutton(
    extras_frame,
    text="Book Rental",
    variable=book_rental_value,
    bg="white"
)
    book_rental_checkbox.pack(anchor="w")

    private_area_checkbox = tk.Checkbutton(
    extras_frame,
    text="Private Area Access",
    variable=private_area_value,
    bg="white"
) 
    
    private_area_checkbox.pack(anchor="w")

    monthly_booklet_checkbox = tk.Checkbutton(
    extras_frame,
    text="Monthly Booklet",
    variable=monthly_booklet_value,
    bg="white"
)    
    monthly_booklet_checkbox.pack(anchor="w")

    ebook_rental_checkbox = tk.Checkbutton(
    extras_frame,
    text="Online eBook Rental",
    variable=ebook_rental_value,
    bg="white"
)
    ebook_rental_checkbox.pack(anchor="w")

    # Create Cost Summary section
    cost_summary_frame = tk.LabelFrame(
    membership_options_frame,
    text="Cost Summary",
    font=("Arial", 10, "bold"),
    bg="white",
    padx=10,
    pady=5
)

    cost_summary_frame.grid(
    row=1,
    column=1,
    padx=(10, 0),
    pady=5,
    sticky="n"
)

    membership_cost_label = tk.Label(
    cost_summary_frame,
    text="Membership",
    bg="white"
)
    membership_cost_label.grid(row=0, column=0, sticky="w")

    membership_cost_amount = tk.Label(
    cost_summary_frame,
    text="$0.00",
    bg="white",
    width=7,
    anchor="e"
)
    membership_cost_amount.grid(row=0, column=1, padx=(10, 0))

    extras_cost_label = tk.Label(
    cost_summary_frame,
    text="Extras",
    bg="white"
)
    extras_cost_label.grid(row=1, column=0, sticky="w")

    extras_cost_amount = tk.Label(
    cost_summary_frame,
    text="$0.00",
    bg="white",
    width=7,
    anchor="e"
)
    extras_cost_amount.grid(row=1, column=1, padx=(10, 0))

    total_cost_label = tk.Label(
    cost_summary_frame,
    text="Total",
    bg="white"
)
    total_cost_label.grid(row=2, column=0, sticky="w", pady=(10, 0))

    total_cost_amount = tk.Label(
    cost_summary_frame,
    text="$0.00",
    bg="white",
    width=7,
    anchor="e"
)
    total_cost_amount.grid(row=2, column=1, padx=(10, 0), pady=(10, 0))

    # Calculate membership costs
    def calculate_costs():
        membership_cost = 0
        extras_cost = 0

        membership_selected = membership_group.get()

        if membership_selected == "Standard":
            membership_cost = standard_cost
        elif membership_selected == "Premium":
            membership_cost = premium_cost
        elif membership_selected == "Kids":
            membership_cost = kids_cost

        # Calculate optional extras
        if book_rental_value.get():
            extras_cost += book_rental_cost

        if private_area_value.get():
            extras_cost += private_area_cost

        if monthly_booklet_value.get():
            extras_cost += monthly_booklet_cost

        if ebook_rental_value.get():
            extras_cost += ebook_rental_cost

        total_cost = membership_cost + extras_cost

        # Apply library card discount
        if library_card_value.get():
            library_discount_amount = total_cost * library_discount
            total_cost -= library_discount_amount

        # Apply annual payment discount
        if payment_group.get() == "Annual":
            annual_membership_cost = membership_cost

            if library_card_value.get():
                annual_membership_cost -= membership_cost * library_discount

            annual_discount = annual_membership_cost / months_per_year
            total_cost -= annual_discount

        membership_cost_amount.config(text=f"${membership_cost:.2f}")
        extras_cost_amount.config(text=f"${extras_cost:.2f}")
        total_cost_amount.config(text=f"${total_cost:.2f}")

    standard_radio.config(command=calculate_costs)
    premium_radio.config(command=calculate_costs)
    kids_radio.config(command=calculate_costs)

    monthly_radio.config(command=calculate_costs)
    annual_radio.config(command=calculate_costs)

    standard_radio.bind("<Return>", lambda event: standard_radio.invoke())
    premium_radio.bind("<Return>", lambda event: premium_radio.invoke())
    kids_radio.bind("<Return>", lambda event: kids_radio.invoke())

    monthly_radio.bind("<Return>", lambda event: monthly_radio.invoke())
    annual_radio.bind("<Return>", lambda event: annual_radio.invoke())

    book_rental_checkbox.config(command=calculate_costs)
    private_area_checkbox.config(command=calculate_costs)
    monthly_booklet_checkbox.config(command=calculate_costs)
    ebook_rental_checkbox.config(command=calculate_costs)

    calculate_costs()

    # Update library card field
    def library_card_changed():
        if library_card_value.get():
            ent_library_id.config(state="normal")
        else:
            library_id_value.set("")
            ent_library_id.config(state="disabled")
            
        calculate_costs()

    # Check if a value contains a number
    def contains_number(value):
        for character in value:
            if character.isdigit():
                return True

        return False

    # Validate form information
    def validate_form():
        valid = True

        # Clear previous visual warnings
        lbl_first_name_warning.config(text="")
        lbl_last_name_warning.config(text="")
        lbl_address_warning.config(text="")
        lbl_mobile_warning.config(text="")
        lbl_library_id_warning.config(text="")

        # Validate first name
        if first_name_value.get() == "":
            lbl_first_name_warning.config(text="* Required")
            valid = False
        elif contains_number(first_name_value.get()):
            lbl_first_name_warning.config(text="* No numbers")
            valid = False

        # Validate last name
        if last_name_value.get() == "":
            lbl_last_name_warning.config(text="* Required")
            valid = False
        elif contains_number(last_name_value.get()):
            lbl_last_name_warning.config(text="* No numbers")
            valid = False

        # Validate address
        if address_value.get() == "":
            lbl_address_warning.config(text="* Required")
            valid = False

        # Validate mobile number
        if mobile_value.get() == "":
            lbl_mobile_warning.config(text="* Required")
            valid = False

        # Validate library card number if selected
        if library_card_value.get():
            if library_id_value.get() == "":
                lbl_library_id_warning.config(text="* Required")
                valid = False
            elif not library_id_value.get().isdigit() or len(library_id_value.get()) != 5:
                lbl_library_id_warning.config(text="* 5 digits")
                valid = False

        return valid

    # Reset the membership form
    def reset_selections():
        first_name_value.set("")
        last_name_value.set("")
        address_value.set("")
        mobile_value.set("")

        membership_group.set("Standard")
        payment_group.set("Monthly")

        book_rental_value.set(False)
        private_area_value.set(False)
        monthly_booklet_value.set(False)
        ebook_rental_value.set(False)

        library_card_value.set(False)
        library_id_value.set("")

        lbl_first_name_warning.config(text="")
        lbl_last_name_warning.config(text="")
        lbl_address_warning.config(text="")
        lbl_mobile_warning.config(text="")
        lbl_library_id_warning.config(text="")

        library_card_changed()

    # Confirm Clear Form
    def confirm_reset():
        if messagebox.askyesno("Confirm Clear Form", "Do you want to clear the form?"):
            reset_selections()

 # Save membership information to the database
    def save_member_to_database():
        conn = sqlite3.connect(database_name)
        cursor = conn.cursor()

        cursor.execute(
            """INSERT INTO Memberships (
                First_Name,
                Last_Name,
                Address,
                Mobile,
                Membership_Plan,
                Payment_Plan,
                Extra_Book_Rental,
                Extra_Private_Area,
                Extra_Booklet,
                Extra_Ebook_Rental,
                Has_Library_Card,
                Library_Card_Number
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                first_name_value.get(),
                last_name_value.get(),
                address_value.get(),
                mobile_value.get(),
                membership_group.get(),
                payment_group.get(),
                book_rental_value.get(),
                private_area_value.get(),
                monthly_booklet_value.get(),
                ebook_rental_value.get(),
                library_card_value.get(),
                library_id_value.get()
            )
        )

        conn.commit()
        conn.close()

    # Submit membership form
    def submit_form():
        if not validate_form():
            messagebox.showinfo("Error", "Please correct the highlighted fields")
            return

        try:
                save_member_to_database()
                messagebox.showinfo(
                    "Success",
                    "Membership information has been saved"
                )
                reset_selections()

        except sqlite3.Error:
                messagebox.showinfo(
                    "Error",
                    "Membership information could not be saved"
                )

    # Create Clear Form button
    clear_form_button = tk.Button(
        registration_frame,
        text="Clear Form",
        font=("Arial", 12),
        width=18,
        command=confirm_reset
    )

    clear_form_button.grid(
    row=1,
    column=0,
    pady=(15, 0)
)

    # Create Add Member button
    add_member_button = tk.Button(
        registration_frame,
        text="Add Member",
        font=("Arial", 12, "bold"),
        width=18,
        command=submit_form
    )

    add_member_button.grid(
    row=1,
    column=1,
    pady=(15, 0)
)

    # Define member detail widgets
    lbl_first_name = tk.Label(
        member_details_frame,
        text="First Name *",
        bg="#D3D3D3"
    )

    ent_first_name = tk.Entry(
            member_details_frame,
            textvariable=first_name_value
        )

    lbl_last_name = tk.Label(
            member_details_frame,
            text="Last Name *",
            bg="#D3D3D3"
        )

    ent_last_name = tk.Entry(
            member_details_frame,
            textvariable=last_name_value
        )

    lbl_address = tk.Label(
            member_details_frame,
            text="Address *",
            bg="#D3D3D3"
        )

    ent_address = tk.Entry(
            member_details_frame,
            textvariable=address_value
        )

    lbl_mobile = tk.Label(
            member_details_frame,
            text="Mobile Number *",
            bg="#D3D3D3"
        )

    ent_mobile = tk.Entry(
            member_details_frame,
            textvariable=mobile_value
        )

    # Define visual validation indicators
    lbl_first_name_warning = tk.Label(
            member_details_frame,
            text="",
            fg="red",
            bg="#D3D3D3"
        )
    lbl_last_name_warning = tk.Label(
            member_details_frame,
            text="",
            fg="red",
            bg="#D3D3D3"
        )
    lbl_address_warning = tk.Label(
            member_details_frame,
            text="",
            fg="red",
            bg="#D3D3D3"
        )
    lbl_mobile_warning = tk.Label(
            member_details_frame,
            text="",
            fg="red",
            bg="#D3D3D3"
        )

    # Position member detail widgets
    lbl_first_name.grid(row=0, column=0, sticky="e", padx=5, pady=5)
    ent_first_name.grid(row=0, column=1, padx=5, pady=5)
    lbl_first_name_warning.grid(row=0, column=2, sticky="w")

    lbl_last_name.grid(row=1, column=0, sticky="e", padx=5, pady=5)
    ent_last_name.grid(row=1, column=1, padx=5, pady=5)
    lbl_last_name_warning.grid(row=1, column=2, sticky="w")

    lbl_address.grid(row=2, column=0, sticky="e", padx=5, pady=5)
    ent_address.grid(row=2, column=1, padx=5, pady=5)
    lbl_address_warning.grid(row=2, column=2, sticky="w")

    lbl_mobile.grid(row=3, column=0, sticky="e", padx=5, pady=5)
    ent_mobile.grid(row=3, column=1, padx=5, pady=5)
    lbl_mobile_warning.grid(row=3, column=2, sticky="w")

    # Define library card widgets
    lbl_library_card = tk.Label(
        member_details_frame,
        text="Has Library Card",
        bg="#D3D3D3"
    )

    cb_library_card = tk.Checkbutton(
        member_details_frame,
        variable=library_card_value,
        command=library_card_changed,
        bg="#D3D3D3"
    )

    lbl_library_id = tk.Label(
        member_details_frame,
        text="Library Card Number",
        bg="#D3D3D3"
    )

    ent_library_id = tk.Entry(
        member_details_frame,
        textvariable=library_id_value
    )

    lbl_library_id_warning = tk.Label(
        member_details_frame,
        text="",
        fg="red",
        bg="#D3D3D3"
    )

    # Position library card widgets
    lbl_library_card.grid(row=4, column=0, sticky="e", padx=5, pady=5)
    cb_library_card.grid(row=4, column=1, sticky="w", padx=5, pady=5)

    lbl_library_id.grid(row=5, column=0, sticky="e", padx=5, pady=5)
    ent_library_id.grid(row=5, column=1, padx=5, pady=5)
    lbl_library_id_warning.grid(row=5, column=2, sticky="w")

    # Disable library card number until selected
    library_card_changed()


# Display the Search Members screen

def show_search_members():
    clear_content_frame()

# Search the membership database

    def search_members():
        
        conn = sqlite3.connect(database_name)
        cursor = conn.cursor()

    # Build the basic search query

        query = f"""SELECT MemberID, First_Name, Last_Name,
                    Membership_Plan, Payment_Plan, Mobile,
                    Library_Card_Number
                    FROM {table_name}"""

        # Build search conditions
        conditions = []
        parameters = []

        # Filter by Member ID if one has been entered
        if search_member_id_value.get() != "":
            conditions.append("MemberID = ?")
            parameters.append(search_member_id_value.get())

        # Filter by First Name if one has been entered
        if search_first_name_value.get() != "":
            if search_partial_match_value.get():
                conditions.append("First_Name LIKE ? COLLATE NOCASE")
                parameters.append("%" + search_first_name_value.get() + "%")
            else:
                conditions.append("LOWER(First_Name) = LOWER(?)")
                parameters.append(search_first_name_value.get())

        # Filter by Last Name if one has been entered
        if search_last_name_value.get() !="":
            if search_partial_match_value.get():
                conditions.append("Last_Name LIKE ? COLLATE NOCASE")
                parameters.append("%" + search_last_name_value.get() + "%")
            else:
                conditions.append("LOWER(Last_Name) = LOWER(?)")
                parameters.append(search_last_name_value.get())

        # Filter by Mobile if one has been entered
        if search_mobile_value.get() != "":
            conditions.append("Mobile = ?")
            parameters.append(search_mobile_value.get())

        # Filter by Membership Plan if one has been selected
        if search_membership_plan_value.get() != "All":
            conditions.append("Membership_Plan = ?")
            parameters.append(search_membership_plan_value.get())

        # Filter by Payment Plan if one has been selected
        if search_payment_plan_value.get() != "All":
            conditions.append("Payment_Plan = ?")
            parameters.append(search_payment_plan_value.get())

        # Construct the final query
        if conditions:
            query += " WHERE " + " AND ".join(conditions)

        try:
            cursor.execute(query, tuple(parameters))
            rows = cursor.fetchall()
            conn.close()

        except sqlite3.Error:
            conn.close()
            messagebox.showinfo(
                "Error",
                "Member search could not be completed"
            )
            return
        
        # Clear previous search results
        for item in results_tree.get_children():
            results_tree.delete(item)

        # Add search results to the table
        for row in rows:
            results_tree.insert("", tk.END, values=row)

        # Update the number of members found
        if(len(rows) == 1):
            results_count.config(text="1 member found")
        else:
            results_count.config(text=f"{len(rows)} members found")

    # Clear filters and search results
    def clear_search_screen():
        clear_search_filters()

        for item in results_tree.get_children():
            results_tree.delete(item)

        results_count.config(text="0 members found")
        first_name_entry.focus_set() 

    # Display header image
    header_image_label = tk.Label(
        content_frame,
        image=header_banner_image,
        bg="white"
    )

    header_image_label.pack(
        pady=(10, 5)
    )

    search_title = tk.Label(
        content_frame,
        text="SEARCH MEMBERS",
        bg="white",
        font=("Arial", 36, "bold")
    )
    search_title.pack(pady=(8, 0))

    search_subtitle = tk.Label(
        content_frame,
        text="Use one or more filters to locate a member",
        bg="white",
        font=("Arial", 16)
    )
    search_subtitle.pack(pady=(0, 5))

# Create search form
    search_form = tk.Frame(
        content_frame,
        bg="#D3D3D3",
        relief="solid",
        bd=1
    )

    search_form.pack(
    pady=(0, 5)
)

    search_filters_title = tk.Label(
        search_form,
        text="Search Filters",
        bg="#D3D3D3",
        font=("Arial", 14, "bold")
    )

    search_filters_title.grid(
        row=0,
        column=0,
        columnspan=3,
        pady=(5, 10)
    )

    search_form.grid_columnconfigure(0, weight=1)
    search_form.grid_columnconfigure(1, weight=1)
    search_form.grid_columnconfigure(2, weight=1)    

# First Name
    first_name_label = tk.Label(
        search_form,
        text="First Name",
        bg="#D3D3D3",
        font=("Arial", 10)
    )

    first_name_label.grid(
        row=1,
        column=0,
        padx=(10, 15),
        pady=(5, 0),
        sticky="w"
    )

    first_name_entry = tk.Entry(
    search_form,
    textvariable=search_first_name_value,
    font=("Arial", 12),
    width=18
)
    
    first_name_entry.grid(
        row=2,
        column=0,
        padx=(10, 15),
        pady=(0, 5),
        sticky="w"
    )

    first_name_entry.focus_set()

    # Last Name
    last_name_label = tk.Label(
        search_form,
        text="Last Name",
        bg="#D3D3D3",
        font=("Arial", 10)
    )
    last_name_label.grid(
        row=3,
        column=0,
        padx=(10, 15),
        pady=(5, 0),
        sticky="w"
    )

    last_name_entry = tk.Entry(
        search_form,
        textvariable=search_last_name_value,
        font=("Arial", 12),
        width=18
    )
    last_name_entry.grid(
        row=4,
        column=0,
        padx=(10, 15),
        pady=(0, 5),
        sticky="w"
    )

 # Member ID
    member_id_label = tk.Label(
        search_form,
        text="Member ID",
        bg="#D3D3D3",
        font=("Arial", 10)
    )
    member_id_label.grid(
        row=5,
        column=0,
        padx=(10, 15),
        pady=(5, 0),
        sticky="w"
    )

    member_id_entry = tk.Entry(
        search_form,
        textvariable=search_member_id_value,
        font=("Arial", 12),
        width=18
    )
    member_id_entry.grid(
        row=6,
        column=0,
        padx=(10, 15),
        pady=(0, 10),
        sticky="w"
    )    

# Mobile Number
    mobile_label = tk.Label(
        search_form,
        text="Mobile Number",
        bg="#D3D3D3",
        font=("Arial", 10)
    )
    mobile_label.grid(
        row=1,
        column=1,
        padx=15,
        pady=(5, 0),
        sticky="w"
    )

    mobile_entry = tk.Entry(
        search_form,
        textvariable=search_mobile_value,
        font=("Arial", 12),
        width=18
    )
    mobile_entry.grid(
        row=2,
        column=1,
        padx=15,
        pady=(0, 5),
        sticky="w"
    )

# Membership Plan
    membership_plan_label = tk.Label(
        search_form,
        text="Membership Plan",
        bg="#D3D3D3",
        font=("Arial", 10)
    )
    membership_plan_label.grid(
        row=1,
        column=2,
        padx=15,
        pady=(5, 0),
        sticky="w"
    )

    membership_plan_dropdown = ttk.Combobox(
        search_form,
        textvariable=search_membership_plan_value,
        values=("All", "Standard", "Premium", "Kids"),
        state="readonly",
        width=16
    )
    membership_plan_dropdown.grid(
        row=2,
        column=2,
        padx=15,
        pady=(0, 5),
        sticky="w"
    )    

     # Payment Plan
    payment_plan_label = tk.Label(
        search_form,
        text="Payment Plan",
        bg="#D3D3D3",
        font=("Arial", 10)
    )
    payment_plan_label.grid(
        row=3,
        column=2,
        padx=15,
        pady=(5, 0),
        sticky="w"
    )

    payment_plan_dropdown = ttk.Combobox(
        search_form,
        textvariable=search_payment_plan_value,
        values=("All", "Monthly", "Annual"),
        state="readonly",
        width=16
    )
    payment_plan_dropdown.grid(
        row=4,
        column=2,
        padx=15,
        pady=(0, 5),
        sticky="w"
    )

# Partial Match
    partial_match_checkbox = tk.Checkbutton(
        search_form,
        text="Partial Match",
        variable=search_partial_match_value,
        bg="#D3D3D3"
    )
    partial_match_checkbox.grid(
        row=6,
        column=1,
        padx=15,
        pady=(0, 10),
        sticky="w"
    )    

# Search Members button
    search_members_button = tk.Button(
    search_form,
    text="Search Members",
    font=("Arial", 10),
    width=18,
    command=search_members
)
    
    search_members_button.grid(
    row=6,
    column=2,
    padx=15,
    pady=(0, 10),
    sticky="w"
)

    search_members_button.bind("<Return>", lambda event: search_members_button.invoke())
    first_name_entry.bind("<Return>", lambda event: search_members_button.invoke())
    last_name_entry.bind("<Return>", lambda event: search_members_button.invoke())
    member_id_entry.bind("<Return>", lambda event: search_members_button.invoke())
    mobile_entry.bind("<Return>", lambda event: search_members_button.invoke())
    membership_plan_dropdown.bind("<Return>", lambda event: search_members_button.invoke())
    payment_plan_dropdown.bind("<Return>", lambda event: search_members_button.invoke())
    

# Clear Filters button
    clear_filters_button = tk.Button(
    search_form,
    text="Clear Filters",
    font=("Arial", 10),
    command=clear_search_screen
)

    clear_filters_button.grid(
    row=4,
    column=1,
    padx=15,
    pady=5,
    sticky="w"
)

    clear_filters_button.bind("<Return>", lambda event: clear_filters_button.invoke())

# Create search results area
    results_frame = tk.Frame(
        content_frame,
        bg="white",
        relief="solid",
        bd=1
    )
    results_frame.pack(
        fill="x",
        padx=45,
        pady=(5, 10)
    )

    results_frame.grid_columnconfigure(0, weight=1)
    results_frame.grid_columnconfigure(1, weight=1)    

    results_title = tk.Label(
        results_frame,
        text="Search Results",
        bg="white",
        font=("Arial", 16)
    )
    results_title.grid(
        row=0,
        column=0,
        padx=10,
        pady=5,
        sticky="w"
    )

    results_count = tk.Label(
        results_frame,
        text="0 members found",
        bg="white",
        font=("Arial", 12),
        relief="solid",
        padx=15,
        pady=2
    )

    results_count.grid(
    row=0,
    column=1,
    padx=10,
    pady=5,
    sticky="e"
)

# Create results table
    results_tree = ttk.Treeview(
        results_frame,
        columns=(
            "ID",
            "First Name",
            "Last Name",
            "Plan",
            "Payment",
            "Mobile",
            "Library Card"
        ),
        show="headings", 
        height=5
    )

    # Set results table headings
    results_tree.heading("ID", text="ID")
    results_tree.heading("First Name", text="First Name")
    results_tree.heading("Last Name", text="Last Name")
    results_tree.heading("Plan", text="Plan")
    results_tree.heading("Payment", text="Payment")
    results_tree.heading("Mobile", text="Mobile")
    results_tree.heading("Library Card", text="Library Card")

    # Set results table headings
    results_tree.column("ID", width=60)
    results_tree.column("First Name", width=110)
    results_tree.column("Last Name", width=110)
    results_tree.column("Plan", width=100)
    results_tree.column("Payment", width=100)
    results_tree.column("Mobile", width=130)
    results_tree.column("Library Card", width=120)

    results_tree.grid(
        row=1,
        column=0,
        columnspan=2,
        padx=10,
        pady=(0, 10),
        sticky="nsew"
    ) 

    # Add vertical scrollbar to results table
    results_scrollbar = ttk.Scrollbar(
        results_frame,
        orient=tk.VERTICAL,
        command=results_tree.yview
    )

    results_tree.configure(
        yscrollcommand=results_scrollbar.set
    )

    results_scrollbar.grid(
        row=1,
        column=2,
        pady=(0, 10),
        padx=(0, 10),
        sticky="ns"
    )   
# Display the Membership Statistics screen

def show_statistics():
    clear_content_frame()

# Get total number of members from the database
    conn = sqlite3.connect(database_name)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM Memberships")
    total_members = cursor.fetchone()[0]

 # Get number of monthly members
    cursor.execute(
        "SELECT COUNT(*) FROM Memberships WHERE Payment_Plan = ?",
        ("Monthly",)
    )
    monthly_members = cursor.fetchone()[0]
 
    # Get number of annual members
    cursor.execute(
        "SELECT COUNT(*) FROM Memberships WHERE Payment_Plan = ?",
        ("Annual",)
    )
    annual_members = cursor.fetchone()[0]

     # Get number of Standard members
    cursor.execute(
        "SELECT COUNT(*) FROM Memberships WHERE Membership_Plan = ?",
        ("Standard",)
    )
    standard_members = cursor.fetchone()[0]

    # Get number of Premium members
    cursor.execute(
        "SELECT COUNT(*) FROM Memberships WHERE Membership_Plan = ?",
        ("Premium",)
    )
    premium_members = cursor.fetchone()[0]

    # Get number of Kids members
    cursor.execute(
        "SELECT COUNT(*) FROM Memberships WHERE Membership_Plan = ?",
        ("Kids",)
    )
    kids_members = cursor.fetchone()[0]

    # Get number of members with Book Rental
    cursor.execute(
        "SELECT COUNT(*) FROM Memberships WHERE Extra_Book_Rental = ?",
        (1,)
    )
    book_rental_members = cursor.fetchone()[0]

    # Get number of members with Private Area Access
    cursor.execute(
        "SELECT COUNT(*) FROM Memberships WHERE Extra_Private_Area = ?",
        (1,)
    )
    private_area_members = cursor.fetchone()[0]

    # Get number of members with Monthly Booklet
    cursor.execute(
        "SELECT COUNT(*) FROM Memberships WHERE Extra_Booklet = ?",
        (1,)
    )
    monthly_booklet_members = cursor.fetchone()[0]

    # Get number of members with Online eBook Rental
    cursor.execute(
        "SELECT COUNT(*) FROM Memberships WHERE Extra_Ebook_Rental = ?",
        (1,)
    )
    ebook_rental_members = cursor.fetchone()[0]

    # Get number of members with no optional extras
    cursor.execute(
        """SELECT COUNT(*) FROM Memberships
        WHERE Extra_Book_Rental = 0
        AND Extra_Private_Area = 0
        AND Extra_Booklet = 0
        AND Extra_Ebook_Rental = 0"""
    )
    no_extras_members = cursor.fetchone()[0]

    # Get number of members with a library card
    cursor.execute(
        "SELECT COUNT(*) FROM Memberships WHERE Has_Library_Card = ?",
        (1,)
    )
    library_card_members = cursor.fetchone()[0]

    conn.close()

     # Calculate approximate monthly income
    def calculate_income(member_amount, cost_per_unit):
        return member_amount * cost_per_unit

     # Calculate grand total approximate monthly income
    grand_total_income = (
        calculate_income(standard_members, standard_cost)
        + calculate_income(premium_members, premium_cost)
        + calculate_income(kids_members, kids_cost)
        + calculate_income(book_rental_members, book_rental_cost)
        + calculate_income(private_area_members, private_area_cost)
        + calculate_income(monthly_booklet_members, monthly_booklet_cost)
        + calculate_income(ebook_rental_members, ebook_rental_cost)
    )

    # Display header image
    header_image_label = tk.Label(
        content_frame,
        image=statistics_banner_image,
        bg="white"
    )

    header_image_label.pack(
        pady=(10, 5)
    )

    # Create page title
    statistics_title = tk.Label(
        content_frame,
        text="MEMBERSHIP STATISTICS",
        bg="white",
        font=("Arial", 36, "bold")
    )

    statistics_title.pack(pady=(20, 0))

    # Create page subtitle
    statistics_subtitle = tk.Label(
        content_frame,
        text="Current membership information for The Aurora Archive",
        bg="white",
        font=("Arial", 16)
    )

    statistics_subtitle.pack(pady=(0, 5))

 # Create statistics summary area
    summary_frame = tk.Frame(
        content_frame,
        bg="white"
    )

    summary_frame.pack(pady=(0, 5))

    # Create Total Members summary
    total_members_frame = tk.Frame(
        summary_frame,
        bg="#D3D3D3",
        relief="solid",
        bd=1,
        width=180,
        height=70
    )

    total_members_frame.pack(
        side="left",
        padx=7
    )

    total_members_frame.pack_propagate(False)

    total_members_title = tk.Label(
        total_members_frame,
        text="Total Members",
        bg="#D3D3D3",
        font=("Arial", 12, "bold")
    )

    total_members_title.pack(pady=(8, 0))

    total_members_value = tk.Label(
        total_members_frame,
        text=str(total_members),
        bg="#D3D3D3",
        font=("Arial", 18, "bold")
    )

    total_members_value.pack()

    # Create Monthly Members summary
    monthly_members_frame = tk.Frame(
        summary_frame,
        bg="#D3D3D3",
        relief="solid",
        bd=1,
        width=180,
        height=70
    )

    monthly_members_frame.pack(
        side="left",
        padx=7
    )

    monthly_members_frame.pack_propagate(False)

    monthly_members_title = tk.Label(
        monthly_members_frame,
        text="Monthly Members",
        bg="#D3D3D3",
        font=("Arial", 12, "bold")
    )

    monthly_members_title.pack(pady=(8, 0))

    monthly_members_value = tk.Label(
        monthly_members_frame,
        text=str(monthly_members),
        bg="#D3D3D3",
        font=("Arial", 18, "bold")
    )

    monthly_members_value.pack()

    # Create Annual Members summary
    annual_members_frame = tk.Frame(
        summary_frame,
        bg="#D3D3D3",
        relief="solid",
        bd=1,
        width=180,
        height=70
    )

    annual_members_frame.pack(
        side="left",
        padx=7
    )

    annual_members_frame.pack_propagate(False)

    annual_members_title = tk.Label(
        annual_members_frame,
        text="Annual Members",
        bg="#D3D3D3",
        font=("Arial", 12, "bold")
    )

    annual_members_title.pack(pady=(8, 0))

    annual_members_value = tk.Label(
        annual_members_frame,
        text=str(annual_members),
        bg="#D3D3D3",
        font=("Arial", 18, "bold")
    )

    annual_members_value.pack()

 # Create statistics details area
    statistics_details_frame = tk.Frame(
        content_frame,
        bg="white"
    )

    statistics_details_frame.pack(
    pady=(0, 2)
    )

    # Create Membership Plans section
    membership_plans_frame = tk.LabelFrame(
        statistics_details_frame,
        text="Membership Plans",
        font=("Arial", 14, "bold"),
        bg="#D3D3D3",
        padx=20,
        pady=10,
        width=300,
        height=180
    )

    membership_plans_frame.grid(
        row=0,
        column=0,
        padx=(0, 10),
        sticky="n"
    )

    membership_plans_frame.grid_propagate(False)

    # Standard membership count
    standard_label = tk.Label(
        membership_plans_frame,
        text="Standard",
        bg="#D3D3D3",
        font=("Arial", 11)
    )

    standard_label.grid(
        row=0,
        column=0,
        sticky="w",
        pady=3
    )

    standard_value = tk.Label(
        membership_plans_frame,
        text=str(standard_members),
        bg="#D3D3D3",
        font=("Arial", 11, "bold")
    )

    standard_value.grid(
        row=0,
        column=1,
        padx=(40, 0),
        pady=3
    )

    # Premium membership count
    premium_label = tk.Label(
        membership_plans_frame,
        text="Premium",
        bg="#D3D3D3",
        font=("Arial", 11)
    )

    premium_label.grid(
        row=1,
        column=0,
        sticky="w",
        pady=3
    )

    premium_value = tk.Label(
        membership_plans_frame,
        text=str(premium_members),
        bg="#D3D3D3",
        font=("Arial", 11, "bold")
    )

    premium_value.grid(
        row=1,
        column=1,
        padx=(40, 0),
        pady=3
    )

    # Kids membership count
    kids_label = tk.Label(
        membership_plans_frame,
        text="Kids",
        bg="#D3D3D3",
        font=("Arial", 11)
    )

    kids_label.grid(
        row=2,
        column=0,
        sticky="w",
        pady=3
    )

    kids_value = tk.Label(
        membership_plans_frame,
        text=str(kids_members),
        bg="#D3D3D3",
        font=("Arial", 11, "bold")
    )

    kids_value.grid(
        row=2,
        column=1,
        padx=(40, 0),
        pady=3
    )

# Create Optional Extras section
    optional_extras_frame = tk.LabelFrame(
        statistics_details_frame,
        text="Optional Extras",
        font=("Arial", 14, "bold"),
        bg="#D3D3D3",
        padx=20,
        pady=0,
        width=300,
        height=200,
        relief="solid",
        bd=1
    )

    optional_extras_frame.grid(
        row=0,
        column=1,
        padx=(10, 0),
        sticky="n"
    )

    optional_extras_frame.grid_propagate(False)

    # Book Rental count
    book_rental_label = tk.Label(
        optional_extras_frame,
        text="Book Rental",
        bg="#D3D3D3",
        font=("Arial", 11)
    )

    book_rental_label.grid(row=0, column=0, sticky="w", pady=2)

    book_rental_count = tk.Label(
        optional_extras_frame,
        text=str(book_rental_members),
        bg="#D3D3D3",
        font=("Arial", 11, "bold")
    )

    book_rental_count.grid(row=0, column=1, padx=(35, 0), pady=2)

    # Private Area Access count
    private_area_label = tk.Label(
        optional_extras_frame,
        text="Private Area Access",
        bg="#D3D3D3",
        font=("Arial", 11)
    )

    private_area_label.grid(row=1, column=0, sticky="w", pady=2)

    private_area_count = tk.Label(
        optional_extras_frame,
        text=str(private_area_members),
        bg="#D3D3D3",
        font=("Arial", 11, "bold")
    )

    private_area_count.grid(row=1, column=1, padx=(35, 0), pady=2)

    # Monthly Booklet count
    monthly_booklet_label = tk.Label(
        optional_extras_frame,
        text="Monthly Booklet",
        bg="#D3D3D3",
        font=("Arial", 11)
    )

    monthly_booklet_label.grid(row=2, column=0, sticky="w", pady=2)

    monthly_booklet_count = tk.Label(
        optional_extras_frame,
        text=str(monthly_booklet_members),
        bg="#D3D3D3",
        font=("Arial", 11, "bold")
    )

    monthly_booklet_count.grid(row=2, column=1, padx=(35, 0), pady=2)

    # Online eBook Rental count
    ebook_rental_label = tk.Label(
        optional_extras_frame,
        text="Online eBook Rental",
        bg="#D3D3D3",
        font=("Arial", 11)
    )

    ebook_rental_label.grid(row=3, column=0, sticky="w", pady=2)

    ebook_rental_count = tk.Label(
        optional_extras_frame,
        text=str(ebook_rental_members),
        bg="#D3D3D3",
        font=("Arial", 11, "bold")
    )

    ebook_rental_count.grid(row=3, column=1, padx=(35, 0), pady=2)

    # No optional extras count
    no_extras_label = tk.Label(
        optional_extras_frame,
        text="No Extras",
        bg="#D3D3D3",
        font=("Arial", 11)
    )

    no_extras_label.grid(row=4, column=0, sticky="w", pady=2)

    no_extras_count = tk.Label(
        optional_extras_frame,
        text=str(no_extras_members),
        bg="#D3D3D3",
        font=("Arial", 11, "bold")
    )

    no_extras_count.grid(row=4, column=1, padx=(35, 0), pady=2)

    # Library Card count
    library_cards_label = tk.Label(
        optional_extras_frame,
        text="Library Cards",
        bg="#D3D3D3",
        font=("Arial", 11)
    )

    library_cards_label.grid(row=5, column=0, sticky="w", pady=2)

    library_cards_count = tk.Label(
        optional_extras_frame,
        text=str(library_card_members),
        bg="#D3D3D3",
        font=("Arial", 11, "bold")
    )

    library_cards_count.grid(row=5, column=1, padx=(35, 0), pady=2)

# Create Approximate Monthly Income section
    income_frame = tk.Frame(
        content_frame,
        bg="white"
    )

    income_frame.pack(
    pady=(0, 0)
    )

    income_title = tk.Label(
        income_frame,
        text="Approximate Monthly Income",
        bg="white",
        font=("Arial", 14, "bold")
    )

    income_title.grid(
        row=0,
        column=0,
        columnspan=4,
        pady=(0, 5)
    )

    # Create income table column headings
    option_heading = tk.Label(
        income_frame,
        text="Option",
        bg="#D3D3D3",
        font=("Arial", 10, "bold"),
        width=22,
        relief="solid",
        bd=1
    )

    option_heading.grid(row=1, column=0, sticky="nsew")

    cost_heading = tk.Label(
        income_frame,
        text="Cost Per Unit",
        bg="#D3D3D3",
        font=("Arial", 10, "bold"),
        width=16,
        relief="solid",
        bd=1
    )

    cost_heading.grid(row=1, column=1, sticky="nsew")

    member_amount_heading = tk.Label(
        income_frame,
        text="Member Amount",
        bg="#D3D3D3",
        font=("Arial", 10, "bold"),
        width=16,
        relief="solid",
        bd=1
    )

    member_amount_heading.grid(row=1, column=2, sticky="nsew")

    total_income_heading = tk.Label(
        income_frame,
        text="Total Income",
        bg="#D3D3D3",
        font=("Arial", 10, "bold"),
        width=16,
        relief="solid",
        bd=1
    )

    total_income_heading.grid(row=1, column=3, sticky="nsew")

# Create Standard Plan income row
    standard_plan_option = tk.Label(
        income_frame,
        text="Standard Plan",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    standard_plan_option.grid(
        row=2,
        column=0,
        sticky="nsew"
    )

    standard_plan_cost = tk.Label(
        income_frame,
        text="$10.00",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    standard_plan_cost.grid(
        row=2,
        column=1,
        sticky="nsew"
    )

    standard_plan_amount = tk.Label(
        income_frame,
        text=str(standard_members),
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    standard_plan_amount.grid(
        row=2,
        column=2,
        sticky="nsew"
    )

    standard_plan_income = tk.Label(
        income_frame,
        text=f"${calculate_income(standard_members, standard_cost):.2f}",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    standard_plan_income.grid(
        row=2,
        column=3,
        sticky="nsew"
    )

 # Create Premium Plan income row
    premium_plan_option = tk.Label(
        income_frame,
        text="Premium Plan",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    premium_plan_option.grid(
        row=3,
        column=0,
        sticky="nsew"
    )

    premium_plan_cost = tk.Label(
        income_frame,
        text="$15.00",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    premium_plan_cost.grid(
        row=3,
        column=1,
        sticky="nsew"
    )

    premium_plan_amount = tk.Label(
        income_frame,
        text=str(premium_members),
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    premium_plan_amount.grid(
        row=3,
        column=2,
        sticky="nsew"
    )

    premium_plan_income = tk.Label(
        income_frame,
        text=f"${calculate_income(premium_members, premium_cost):.2f}",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    premium_plan_income.grid(
        row=3,
        column=3,
        sticky="nsew"
    )

# Create Kids Plan income row
    kids_plan_option = tk.Label(
        income_frame,
        text="Kids Plan",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    kids_plan_option.grid(
        row=4,
        column=0,
        sticky="nsew"
    )

    kids_plan_cost = tk.Label(
        income_frame,
        text="$5.00",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    kids_plan_cost.grid(
        row=4,
        column=1,
        sticky="nsew"
    )

    kids_plan_amount = tk.Label(
        income_frame,
        text=str(kids_members),
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    kids_plan_amount.grid(
        row=4,
        column=2,
        sticky="nsew"
    )

    kids_plan_income = tk.Label(
        income_frame,
        text=f"${calculate_income(kids_members, kids_cost):.2f}",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    kids_plan_income.grid(
        row=4,
        column=3,
        sticky="nsew"
    )

    # Align income table values
    standard_plan_option.config(anchor="w", padx=8)
    premium_plan_option.config(anchor="w", padx=8)
    kids_plan_option.config(anchor="w", padx=8)

    standard_plan_cost.config(anchor="e", padx=8)
    premium_plan_cost.config(anchor="e", padx=8)
    kids_plan_cost.config(anchor="e", padx=8)

    standard_plan_income.config(anchor="e", padx=8)
    premium_plan_income.config(anchor="e", padx=8)
    kids_plan_income.config(anchor="e", padx=8) 

# Create Book Rental income row
    book_rental_option = tk.Label(
        income_frame,
        text="Book Rental",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="w",
        padx=8
    )

    book_rental_option.grid(
        row=5,
        column=0,
        sticky="nsew"
    )

    book_rental_cost_label = tk.Label(
        income_frame,
        text="$5.00",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="e",
        padx=8
    )

    book_rental_cost_label.grid(
        row=5,
        column=1,
        sticky="nsew"
    )

    book_rental_amount = tk.Label(
        income_frame,
        text=str(book_rental_members),
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    book_rental_amount.grid(
        row=5,
        column=2,
        sticky="nsew"
    )

    book_rental_income = tk.Label(
        income_frame,
        text=f"${calculate_income(book_rental_members, book_rental_cost):.2f}",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="e",
        padx=8
    )

    book_rental_income.grid(
        row=5,
        column=3,
        sticky="nsew"
    )

 # Create Private Area Access income row
    private_area_option = tk.Label(
        income_frame,
        text="Private Area Access",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="w",
        padx=8
    )

    private_area_option.grid(
        row=6,
        column=0,
        sticky="nsew"
    )

    private_area_cost_label = tk.Label(
        income_frame,
        text="$15.00",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="e",
        padx=8
    )

    private_area_cost_label.grid(
        row=6,
        column=1,
        sticky="nsew"
    )

    private_area_amount = tk.Label(
        income_frame,
        text=str(private_area_members),
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    private_area_amount.grid(
        row=6,
        column=2,
        sticky="nsew"
    )

    private_area_income = tk.Label(
        income_frame,
        text=f"${calculate_income(private_area_members, private_area_cost):.2f}",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="e",
        padx=8
    )

    private_area_income.grid(
        row=6,
        column=3,
        sticky="nsew"
    )

# Create Monthly Booklet income row
    monthly_booklet_option = tk.Label(
        income_frame,
        text="Monthly Booklet",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="w",
        padx=8
    )

    monthly_booklet_option.grid(
        row=7,
        column=0,
        sticky="nsew"
    )

    monthly_booklet_cost_label = tk.Label(
        income_frame,
        text="$2.00",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="e",
        padx=8
    )

    monthly_booklet_cost_label.grid(
        row=7,
        column=1,
        sticky="nsew"
    )

    monthly_booklet_amount = tk.Label(
        income_frame,
        text=str(monthly_booklet_members),
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    monthly_booklet_amount.grid(
        row=7,
        column=2,
        sticky="nsew"
    )

    monthly_booklet_income = tk.Label(
        income_frame,
        text=f"${calculate_income(monthly_booklet_members, monthly_booklet_cost):.2f}",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="e",
        padx=8
    )

    monthly_booklet_income.grid(
        row=7,
        column=3,
        sticky="nsew"
    )

# Create Online eBook Rental income row
    ebook_rental_option = tk.Label(
        income_frame,
        text="Online eBook Rental",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="w",
        padx=8
    )

    ebook_rental_option.grid(
        row=8,
        column=0,
        sticky="nsew"
    )

    ebook_rental_cost_label = tk.Label(
        income_frame,
        text="$5.00",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="e",
        padx=8
    )

    ebook_rental_cost_label.grid(
        row=8,
        column=1,
        sticky="nsew"
    )

    ebook_rental_amount = tk.Label(
        income_frame,
        text=str(ebook_rental_members),
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1
    )

    ebook_rental_amount.grid(
        row=8,
        column=2,
        sticky="nsew"
    )

    ebook_rental_income = tk.Label(
        income_frame,
        text=f"${calculate_income(ebook_rental_members, ebook_rental_cost):.2f}",
        bg="white",
        font=("Arial", 10),
        relief="solid",
        bd=1,
        anchor="e",
        padx=8
    )

    ebook_rental_income.grid(
        row=8,
        column=3,
        sticky="nsew"
    )

 # Create Grand Total income row
    grand_total_label = tk.Label(
        income_frame,
        text="Grand Total",
        bg="#D3D3D3",
        font=("Arial", 10, "bold"),
        relief="solid",
        bd=1,
        anchor="w",
        padx=8
    )

    grand_total_label.grid(
        row=9,
        column=0,
        columnspan=3,
        sticky="nsew"
    )

    grand_total_value = tk.Label(
        income_frame,
        text=f"${grand_total_income:.2f}",
        bg="#D3D3D3",
        font=("Arial", 10, "bold"),
        relief="solid",
        bd=1,
        anchor="e",
        padx=8
    )

    grand_total_value.grid(
        row=9,
        column=3,
        sticky="nsew"
    )

# Create Refresh Statistics button
    refresh_statistics_button = tk.Button(
        content_frame,
        text="Refresh Statistics",
        font=("Arial", 11),
        command=show_statistics
    )

    refresh_statistics_button.pack(
    pady=(0, 0)
    )

# Display the Help & User Guide screen

def show_help():
    clear_content_frame()

    # Display header image
    header_image_label = tk.Label(
        content_frame,
        image=header_banner_image,
        bg="white"
    )

    header_image_label.pack(
        pady=(10, 5)
    )

    # Create page title
    help_title = tk.Label(
        content_frame,
        text="HELP & USER GUIDE",
        bg="white",
        font=("Arial", 36, "bold")
    )

    help_title.pack(pady=(5, 0))

    # Create page subtitle
    help_subtitle = tk.Label(
        content_frame,
        text="Information to help you use The Aurora Archive system",
        bg="white",
        font=("Arial", 16)
    )

    help_subtitle.pack(pady=(0, 5))

# Create Membership Registration help section
    registration_help_frame = tk.LabelFrame(
        content_frame,
        text="Membership Registration",
        font=("Arial", 14, "bold"),
        bg="#D3D3D3",
        padx=15,
        pady=10
    )

    registration_help_frame.pack(
        fill="x",
        padx=80,
        pady=(5, 5)
    )

    registration_help_text = tk.Label(
        registration_help_frame,
        text=(
            "• Complete all required fields\n"
            "• Select a membership plan and payment plan\n"
            "• Choose any optional extras\n"
            "• Enter library card details if applicable\n"
            "• Click Add Member to save the new member"
        ),
        bg="#D3D3D3",
        font=("Arial", 11),
        justify="left",
        anchor="w"
    )

    registration_help_text.pack(
        fill="x",
        anchor="w"
    )

# Create Search Members help section
    search_help_frame = tk.LabelFrame(
        content_frame,
        text="Search Members",
        font=("Arial", 14, "bold"),
        bg="#D3D3D3",
        padx=15,
        pady=10
    )

    search_help_frame.pack(
        fill="x",
        padx=80,
        pady=5
    )

    search_help_text = tk.Label(
        search_help_frame,
        text=(
            "• Search using Member ID, name, mobile number, membership plan or payment plan\n"
            "• Combine multiple search options to narrow the results\n"
            "• Use Partial Match when searching for part of a name\n"
            "• Search is not case sensitive\n"
            "• Matching members will appear in the results table"
        ),
        bg="#D3D3D3",
        font=("Arial", 11),
        justify="left",
        anchor="w"
    )

    search_help_text.pack(
        fill="x",
        anchor="w"
    )

 # Create Statistics help section
    statistics_help_frame = tk.LabelFrame(
        content_frame,
        text="Statistics",
        font=("Arial", 14, "bold"),
        bg="#D3D3D3",
        padx=15,
        pady=10
    )

    statistics_help_frame.pack(
        fill="x",
        padx=80,
        pady=5
    )

    statistics_help_text = tk.Label(
        statistics_help_frame,
        text=(
            "• View total, monthly and annual member counts\n"
            "• See the number of members in each membership plan\n"
            "• View counts for optional extras and library card use\n"
            "• Check the monthly income table for membership options\n"
            "• Click Refresh Statistics to update the displayed figures"
        ),
        bg="#D3D3D3",
        font=("Arial", 11),
        justify="left",
        anchor="w"
    )

    statistics_help_text.pack(
        fill="x",
        anchor="w"
    )

# Create Return to Main Menu button
    return_main_button = tk.Button(
        content_frame,
        text="Return to Main Menu",
        font=("Arial", 12),
        command=show_main_menu
    )

    return_main_button.pack(
        pady=(10, 0)
    )    

# Display sidebar logo
logo_label = tk.Label(
    sidebar,
    image=logo_panel_image,
    bg="#D3D3D3"
)

logo_label.pack(
    pady=(20, 15)
)

# Create Main Menu navigation button
btn_main = tk.Button(
    sidebar,
    text="Main Menu",
    font=("Arial", 14),
    command=show_main_menu
)

btn_main.pack(fill="x", padx=20, pady=5)

btn_new = tk.Button(
    sidebar,
    text="New Member",
    font=("Arial", 14),
    command=show_new_member
)
btn_new.pack(fill="x", padx=20, pady=5)

btn_search = tk.Button(
    sidebar,
    text="Search Members",
    font=("Arial", 14),
    command=show_search_members
)
btn_search.pack(fill="x", padx=20, pady=5)

btn_stats = tk.Button(
    sidebar,
    text="Statistics",
    font=("Arial", 14),
    command=show_statistics
)
btn_stats.pack(fill="x", padx=20, pady=5)

btn_help = tk.Button(
    sidebar,
    text="Help",
    font=("Arial", 14),
    command=show_help
)
btn_help.pack(fill="x", padx=20, pady=5)

# Display decorative sidebar image
sidebar_books_label = tk.Label(
    sidebar,
    image=sidebar_books_image,
    bg="#D3D3D3"
)

sidebar_books_label.pack(
    pady=(15, 0)
)

# Display Main Menu when the application starts
show_main_menu()

root.mainloop()