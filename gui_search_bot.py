import tkinter as tk
from tkinter import messagebox
import wikipedia

# Function to search information
def search_info():
    query = entry.get()

    if query == "":
        messagebox.showwarning("Warning", "Please enter something!")
        return

    try:
        result = wikipedia.summary(query, sentences=3)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, result)

    except wikipedia.exceptions.DisambiguationError:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, "More than one result found. Be specific.")

    except wikipedia.exceptions.PageError:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, "No information found.")

    except Exception as e:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, f"Error: {e}")


# Main Window
root = tk.Tk()
root.title("SearchBot")
root.geometry("600x450")

# Heading
heading = tk.Label(root, text="SearchBot", font=("Arial", 22, "bold"))
heading.pack(pady=10)

# Search box
entry = tk.Entry(root, width=40, font=("Arial", 14))
entry.pack(pady=10)

# Search button
search_button = tk.Button(root, text="Search", command=search_info, font=("Arial", 12))
search_button.pack(pady=5)

# Output area
output_text = tk.Text(root, height=15, width=65, font=("Arial", 11))
output_text.pack(pady=10)

# Run window
root.mainloop()
