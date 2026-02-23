import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3
import webbrowser

# ----------------- Start Database -----------------
conn = sqlite3.connect("netflix_clone.db")
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        plan TEXT NOT NULL
    )
''')
cursor.execute('''
    CREATE TABLE IF NOT EXISTS favorites (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        image TEXT NOT NULL
    )
''')
conn.commit()
conn.close()

# ----------------- Open Video -----------------
def open_video(url):
    webbrowser.open(url)

# ----------------- Learning Page -----------------
def open_learning_screen():
    learning_screen = tk.Toplevel()
    learning_screen.title("Learning Hub")
    learning_screen.geometry("600x600")
    learning_screen.configure(bg="#1e1e1e")
    
    # Custom cursor
    learning_screen.config(cursor="hand2")

    # Data structure for specializations
    specializations = {
        "Python": [
            {"title": "1. Introduction to Python", "image": "python.png", "url": "https://www.youtube.com/watch?v=rfscVS0vtbw"},
            {"title": "2. Python Variables", "image": "python.png", "url": "https://www.youtube.com/watch?v=ohCDWZgNIU0"},
            {"title": "3. Python Loops", "image": "python.png", "url": "https://www.youtube.com/watch?v=6iF8Xb7Z3wQ"},
            {"title": "4. Python Functions", "image": "python.png", "url": "https://www.youtube.com/watch?v=NSbOtYzIQI0"},
            {"title": "5. Python OOP", "image": "python.png", "url": "https://www.youtube.com/watch?v=JeznW_7DlB0"},
        ],
        "Tkinter": [
            {"title": "1. Tkinter GUI", "image": "tkinter.png", "url": "https://www.youtube.com/watch?v=YXPyB4X6qJk"},
            {"title": "2. Tkinter Buttons", "image": "tkinter.png", "url": "https://www.youtube.com/watch?v=RJB1Ek2Ko_Y"},
            {"title": "3. Tkinter Layouts", "image": "tkinter.png", "url": "https://www.youtube.com/watch?v=bsG1GI4Z0o4"},
            {"title": "4. Tkinter Events", "image": "tkinter.png", "url": "https://www.youtube.com/watch?v=ATKx2Lu_qbA"},
            {"title": "5. Advanced Widgets", "image": "tkinter.png", "url": "https://www.youtube.com/watch?v=-3lqUHeZs_0"},
        ],
        "SQLite": [
            {"title": "1. SQLite Basics", "image": "sqlite.png", "url": "https://www.youtube.com/watch?v=byHcYRpM-74"},
            {"title": "2. CRUD Operations", "image": "sqlite.png", "url": "https://www.youtube.com/watch?v=byHcYRpM-74"},
            {"title": "3. Joins in SQLite", "image": "sqlite.png", "url": "https://www.youtube.com/watch?v=9yeOJ0ZMUYw"},
            {"title": "4. Foreign Keys", "image": "sqlite.png", "url": "https://www.youtube.com/watch?v=dc1pZDyVYI0"},
            {"title": "5. SQLite in Python", "image": "sqlite.png", "url": "https://www.youtube.com/watch?v=byHcYRpM-74"},
        ],
        "Web Scraping": [
            {"title": "1. Basics of Web Scraping", "image": "scraping.png", "url": "https://www.youtube.com/watch?v=ng2o98kJbY0"},
            {"title": "2. BeautifulSoup", "image": "scraping.png", "url": "https://www.youtube.com/watch?v=87Gx3U0BDlo"},
            {"title": "3. Scrapy Framework", "image": "scraping.png", "url": "https://www.youtube.com/watch?v=XVv6mJpFOb0"},
            {"title": "4. Selenium", "image": "scraping.png", "url": "https://www.youtube.com/watch?v=j7VZsCCnptM"},
            {"title": "5. Exporting Data", "image": "scraping.png", "url": "https://www.youtube.com/watch?v=_vGJk5ezEZs"},
        ],
        "UI Design": [
            {"title": "1. Netflix UI Intro", "image": "netflix.png", "url": "https://www.youtube.com/watch?v=1uCwlmLtm3s"},
            {"title": "2. Designing Layouts", "image": "netflix.png", "url": "https://www.youtube.com/watch?v=PwWHL3RyQgk"},
            {"title": "3. Theming Basics", "image": "netflix.png", "url": "https://www.youtube.com/watch?v=x0uinJvhNxI"},
            {"title": "4. Color Psychology", "image": "netflix.png", "url": "https://www.youtube.com/watch?v=pmC9TUtTZKA"},
            {"title": "5. Animation & Effects", "image": "netflix.png", "url": "https://www.youtube.com/watch?v=WaY3VtvZfHs"},
        ],
        "Web Development": [
            {"title": "1. HTML Basics", "image": "html.png", "url": "https://www.youtube.com/watch?v=pQN-pnXPaVg"},
            {"title": "2. CSS Crash Course", "image": "css.png", "url": "https://www.youtube.com/watch?v=yfoY53QXEnI"},
            {"title": "3. JavaScript Essentials", "image": "js.png", "url": "https://www.youtube.com/watch?v=W6NZfCO5SIk"},
            {"title": "4. React Introduction", "image": "react.png", "url": "https://www.youtube.com/watch?v=DLX62G4lc44"},
            {"title": "5. Building Websites", "image": "website.png", "url": "https://www.youtube.com/watch?v=3JluqTojuME"}
        ],
        "Data Science": [
            {"title": "1. Intro to Data Science", "image": "data.png", "url": "https://www.youtube.com/watch?v=ua-CiDNNj30"},
            {"title": "2. NumPy Tutorial", "image": "numpy.png", "url": "https://www.youtube.com/watch?v=QUT1VHiLmmI"},
            {"title": "3. Pandas Tutorial", "image": "pandas.png", "url": "https://www.youtube.com/watch?v=vmEHCJofslg"},
            {"title": "4. Matplotlib Guide", "image": "matplotlib.png", "url": "https://www.youtube.com/watch?v=UO98lJQ3QGI"},
            {"title": "5. Scikit-Learn Intro", "image": "sklearn.png", "url": "https://www.youtube.com/watch?v=0Lt9w-BxKFQ"}
        ],
        "Mobile Development": [
            {"title": "1. Android Development", "image": "android.png", "url": "https://www.youtube.com/watch?v=F1BiqwskWpE"},
            {"title": "2. iOS Development", "image": "ios.png", "url": "https://www.youtube.com/watch?v=7JLZXK2F7fM"},
            {"title": "3. Flutter Basics", "image": "flutter.png", "url": "https://www.youtube.com/watch?v=1gDhl4leEzA"},
            {"title": "4. Kotlin for Beginners", "image": "kotlin.png", "url": "https://www.youtube.com/watch?v=F9UC9DYu6Hk"},
            {"title": "5. React Native Essentials", "image": "reactnative.png", "url": "https://www.youtube.com/watch?v=0-S5a0eXPoc"}
        ],
        "Machine Learning": [
            {"title": "1. Introduction to Machine Learning", "image": "ml.png", "url": "https://www.youtube.com/watch?v=GwIo3gDPVfY"},
            {"title": "2. Linear Regression", "image": "lr.png", "url": "https://www.youtube.com/watch?v=nk2CQITm_eo"},
            {"title": "3. Deep Learning Basics", "image": "dl.png", "url": "https://www.youtube.com/watch?v=aircAruvnKk"},
            {"title": "4. TensorFlow 2.0 Tutorial", "image": "tensorflow.png", "url": "https://www.youtube.com/watch?v=tPYj3fFJGjk"},
            {"title": "5. Building Neural Networks", "image": "nn.png", "url": "https://www.youtube.com/watch?v=6JveYrFuXAk"}
        ],
        "Cloud Computing": [
            {"title": "1. Introduction to Cloud Computing", "image": "cloud.png", "url": "https://www.youtube.com/watch?v=2PqzYxw7oNQ"},
            {"title": "2. AWS Fundamentals", "image": "aws.png", "url": "https://www.youtube.com/watch?v=Ia-UEYYR44s"},
            {"title": "3. Azure for Beginners", "image": "azure.png", "url": "https://www.youtube.com/watch?v=U5tpT1g0dLM"},
            {"title": "4. Google Cloud Basics", "image": "gcp.png", "url": "https://www.youtube.com/watch?v=6wGVx7ExU8A"},
            {"title": "5. DevOps Essentials", "image": "devops.png", "url": "https://www.youtube.com/watch?v=E2R39g9PBt4"}
        ],
        "Cybersecurity": [
            {"title": "1. Introduction to Cybersecurity", "image": "cybersecurity.png", "url": "https://www.youtube.com/watch?v=Ll8e_MnSxRk"},
            {"title": "2. Ethical Hacking Basics", "image": "ethicalhacking.png", "url": "https://www.youtube.com/watch?v=I5YX5mXNoF0"},
            {"title": "3. Network Security", "image": "networksecurity.png", "url": "https://www.youtube.com/watch?v=V6F9N39-X0c"},
            {"title": "4. Penetration Testing", "image": "pentesting.png", "url": "https://www.youtube.com/watch?v=ZpGJ7c2dld8"},
            {"title": "5. Cryptography Fundamentals", "image": "crypto.png", "url": "https://www.youtube.com/watch?v=NmM0kFU5h9A"}
        ],
        "Game Development": [
            {"title": "1. Unity 3D Basics", "image": "unity.png", "url": "https://www.youtube.com/watch?v=IlKaB1etrik"},
            {"title": "2. Unreal Engine Essentials", "image": "unreal.png", "url": "https://www.youtube.com/watch?v=5h5N6S2TSTs"},
            {"title": "3. Game Programming with C++", "image": "cpp.png", "url": "https://www.youtube.com/watch?v=ZzaoJihWAyk"},
            {"title": "4. VR Development Basics", "image": "vr.png", "url": "https://www.youtube.com/watch?v=IwdDi7idQ9E"},
            {"title": "5. Game Design Principles", "image": "gamedesign.png", "url": "https://www.youtube.com/watch?v=sH5lGHcXQW0"}
        ]
    }

    images = []
    lesson_status = {}
    like_counts = {}

    for category in specializations:
        for lesson in specializations[category]:
            lesson_status[lesson['title']] = False
            like_counts[lesson['title']] = 0

    def toggle_viewed(title, label):
        lesson_status[title] = not lesson_status[title]
        label.config(text="Watched" if lesson_status[title] else "Not Watched",
                     fg="green" if lesson_status[title] else "red")

    def like_lesson(title, label):
        like_counts[title] += 1
        label.config(text=f"Likes: {like_counts[title]}")

    def add_to_favorites(title, image):
        conn = sqlite3.connect("netflix_clone.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO favorites (title, image) VALUES (?, ?)", (title, image))
        conn.commit()
        conn.close()
        messagebox.showinfo("Added to Favorites", f"{title} has been added to your favorites.")

    def display_lessons(lesson_list):
        for widget in content_frame.winfo_children():
            widget.destroy()
        for lesson in lesson_list:
            frame = tk.Frame(content_frame, bg="#2a2a2a", padx=10, pady=5)
            frame.pack(fill="x", pady=5)

            try:
                img = Image.open(lesson["image"])
                img = img.resize((40, 40))
                photo = ImageTk.PhotoImage(img)
                images.append(photo)
                tk.Label(frame, image=photo, bg="#2a2a2a").pack(side="left", padx=5)
            except:
                pass

            text_frame = tk.Frame(frame, bg="#2a2a2a")
            text_frame.pack(side="left", padx=5)

            tk.Label(text_frame, text=lesson["title"], fg="white", bg="#2a2a2a", font=("Arial", 12)).pack(anchor="w")

            status_label = tk.Label(text_frame, text="Not Watched", fg="red", bg="#2a2a2a", font=("Arial", 10))
            status_label.pack(anchor="w")

            controls_frame = tk.Frame(frame, bg="#2a2a2a")
            controls_frame.pack(side="right")

            like_label = tk.Label(controls_frame, text=f"Likes: {like_counts[lesson['title']]}", fg="white", bg="#2a2a2a")
            like_label.pack()

            tk.Button(controls_frame, text="Watched", command=lambda l=lesson: toggle_viewed(l['title'], status_label), bg="gray", fg="white", width=10).pack(pady=2)
            tk.Button(controls_frame, text="Like", command=lambda l=lesson: like_lesson(l['title'], like_label), bg="gray", fg="white", width=10).pack(pady=2)
            tk.Button(controls_frame, text="Add to Favorites", command=lambda l=lesson: add_to_favorites(l['title'], l['image']), bg="gray", fg="white", width=15).pack(pady=2)
            tk.Button(controls_frame, text="Watch Video", command=lambda url=lesson['url']: open_video(url), bg="gray", fg="white", width=15).pack(pady=2)

    def search_lessons():
        query = search_entry.get().lower()
        filtered = [lesson for cat in specializations.values() for lesson in cat if query in lesson['title'].lower()]
        display_lessons(filtered)

    tk.Label(learning_screen, text="Learning Hub", font=("Arial", 18, "bold"), fg="white", bg="#1e1e1e").pack(pady=10)
    
    menu = ttk.Combobox(learning_screen, values=list(specializations.keys()))
    menu.pack(pady=5)
    menu.set("Select Specialization")
    menu.bind("<<ComboboxSelected>>", lambda e: display_lessons(specializations[menu.get()]))

    search_entry = tk.Entry(learning_screen, width=40)
    search_entry.pack(pady=5)
    tk.Button(learning_screen, text="Search", command=search_lessons, bg="gray", fg="white").pack(pady=5)

    canvas = tk.Canvas(learning_screen, bg="#1e1e1e", highlightthickness=0)
    scrollbar = tk.Scrollbar(learning_screen, orient="vertical", command=canvas.yview)
    content_frame = tk.Frame(canvas, bg="#1e1e1e")

    content_frame.bind(
        "<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=content_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")


# ----------------- Main Page -----------------
def open_main_page():
    root.withdraw()
    main_window = tk.Toplevel()
    main_window.title("Netflix Clone - Main Page")
    main_window.geometry("400x300")
    main_window.configure(bg="#141414")

    tk.Label(main_window, text="NETFLIX", font=("Arial", 24, "bold"), fg="red", bg="#141414").pack(pady=10)
    tk.Label(main_window, text="Welcome to the main page!", fg="white", bg="#141414", font=("Arial", 14)).pack(pady=5)
    tk.Button(main_window, text="Go to Learning Hub", command=open_learning_screen, bg="red", fg="white").pack(pady=30)
    tk.Button(main_window, text="Favorites", command=open_favorites_screen, bg="red", fg="white").pack(pady=10) 

    main_window.protocol("WM_DELETE_WINDOW", lambda: (main_window.destroy(), root.deiconify()))

# ----------------- Save User Data -----------------
def save_data():
    username = entry_username.get()
    plan = combo_plan.get()

    if username == "" or plan == "":
        messagebox.showerror("Error", "Please fill in all fields")
        return

    conn = sqlite3.connect("netflix_clone.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, plan) VALUES (?, ?)", (username, plan))
    conn.commit()
    conn.close()

    messagebox.showinfo("Success!", "User has been successfully registered!")
    entry_username.delete(0, tk.END)
    combo_plan.set("")
    open_main_page()
    
def open_favorites_screen():
    fav_screen = tk.Toplevel()
    fav_screen.title("Your Favorites")
    fav_screen.geometry("500x500")
    fav_screen.configure(bg="#1e1e1e")

    conn = sqlite3.connect("netflix_clone.db")
    cursor = conn.cursor()
    cursor.execute("SELECT title, image FROM favorites")
    favorites = cursor.fetchall()
    conn.close()

    for title, image_path in favorites:
        frame = tk.Frame(fav_screen, bg="#2a2a2a", pady=10)
        frame.pack(fill="x", pady=5, padx=5)

        try:
            img = Image.open(image_path)
            img = img.resize((40, 40))
            photo = ImageTk.PhotoImage(img)
            tk.Label(frame, image=photo, bg="#2a2a2a").pack(side="left", padx=5)
            # нужно сохранить ссылку на изображение
            frame.image = photo
        except:
            pass

        tk.Label(frame, text=title, fg="white", bg="#2a2a2a", font=("Arial", 12)).pack(side="left", padx=10)




# ----------------- Login Window -----------------
root = tk.Tk()
root.title("Netflix Clone - Sign Up")
root.geometry("400x300")
root.configure(bg="#141414")

root.config(cursor="hand2")

tk.Label(root, text="NETFLIX", font=("Arial", 24, "bold"), fg="red", bg="#141414").pack(pady=10)
tk.Label(root, text="Username:", fg="white", bg="#141414").pack()
entry_username = tk.Entry(root, width=30)
entry_username.pack(pady=5)
tk.Label(root, text="Select Plan:", fg="white", bg="#141414").pack()
combo_plan = ttk.Combobox(root, values=["Basic", "Standard", "Premium"])
combo_plan.pack(pady=5)
tk.Button(root, text="Sign Up", command=save_data, bg="red", fg="white").pack(pady=15)

root.mainloop()
