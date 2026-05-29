import tkinter as tk
from tkinter import filedialog, messagebox
import threading
from lib.logic import process_image

def start_processing():
  input_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg")])
  if not input_path:
    return
  
  output_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])
  if not output_path:
    return
  
  def run_task():
    try:
      status_label.config(text="Processing... please wait.")
      process_image(input_path, output_path)
      status_label.config(text="Done! Image saved to: " + output_path)
      messagebox.showinfo("Success", "Background removed successfully!")
    except Exception as e:
      status_label.config(text="Error!")
      messagebox.showerror("Error", f"An error occurred: {str(e)}")
      
  threading.Thread(target=run_task).start()
  
root = tk.Tk()
root.title("BGone - Background Remover")
root.geometry("400x200")

btn = tk.Button(root, text="Select Image and Remove Background", command=start_processing, height=2, width=30)
btn.pack(pady=50)

status_label = tk.Label(root, text="Ready to process image.")
status_label.pack()

print("Attempting to start the application...")

try:
  root.mainloop()
  print("Application closed.")
except Exception as e:
  print(f"An error occurred: {str(e)}")