from tkinter import *
from tkinter import filedialog, messagebox

root = Tk()
root.geometry("350x150")
root.title("Image Encryptor")

def encrypt_image():
    try:
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif")]
        )
        if not file_path:
            return

        key_text = entry1.get("1.0", END).strip()
        if not key_text.isdigit():
            messagebox.showerror("Invalid Key", "Please enter a numeric key.")
            return

        key = int(key_text)

        with open(file_path, 'rb') as f:
            image = bytearray(f.read())

        for index, value in enumerate(image):
            image[index] = value ^ key

        with open(file_path, 'wb') as f:
            f.write(image)

        messagebox.showinfo("Success", "Image encrypted/decrypted successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred:\n{e}")


Label(root, text="Enter Key:").place(x=50, y=70)

entry1 = Text(root, width=15, height=1)
entry1.place(x=115, y=70)

b1 = Button(root, text="Encrypt / Decrypt", command=encrypt_image)
b1.place(x=120, y=30)

root.mainloop()
