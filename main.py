import os
import fitz
import tkinter as tk
from tkinter import filedialog
from threading import Thread


class PDFtoPNGConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF to PNG Converter")
        self.root.geometry("300x150")

        self.label = tk.Label(root, text="Select a PDF file:")
        self.label.pack(pady=10)

        self.convert_button = tk.Button(root, text="Convert to book", command=self.convert_pdf_thread)
        self.convert_button.pack()

        self.progress_label = tk.Label(root, text="")
        self.progress_label.pack(pady=10)

        self.complete_label = tk.Label(root, text="")
        self.complete_label.pack(pady=10)

    def convert_pdf_thread(self):
        pdf_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])

        if pdf_path:
            self.convert_button.config(state="disabled")
            self.progress_label.config(text="Converting... Please wait.")
            self.complete_label.config(text="")

            thread = Thread(target=self.convert_pdf, args=(pdf_path,))
            thread.start()

    def convert_pdf(self, pdf_path):
        page_count = self.convert_pdf_to_png(pdf_path)

        self.progress_label.config(text="")
        self.complete_label.config(text=f"Conversion complete. {page_count} pages in the book.")
        self.convert_button.config(state="normal")

    @staticmethod
    def convert_pdf_to_png(pdf_path):
        if not os.path.isdir("./kitap/samples/magazine/pages"):
            os.makedirs("./kitap/samples/magazine/pages")

        pdf_file = fitz.open(pdf_path)

        pageNumber = 0
        for page_index in range(pdf_file.page_count):
            pageNumber = pageNumber + 1
            page = pdf_file.load_page(page_index)

            # create the PNG image filenames
            image_filename = f"./kitap/samples/magazine/pages/page-{page_index + 1}.png"
            image_large_filename = f"./kitap/samples/magazine/pages/page-{page_index + 1}-large.png"

            # create the regions JSON filename and directory if not exists
            regions_dir = "./kitap/samples/magazine/pages/regions"
            if not os.path.isdir(regions_dir):
                os.makedirs(regions_dir)
            regions_filename = f"{regions_dir}/{page_index + 1}-region.json"

            # create an empty regions JSON file
            with open(regions_filename, "w") as f:
                f.write("{}")

            # set the DPI of the page
            dpi = 100

            # render the page as a PNG image
            pix = page.get_pixmap(matrix=fitz.Matrix(dpi / 72, dpi / 72))
            pix.save(image_filename, "png")
            pix = page.get_pixmap(matrix=fitz.Matrix((dpi*2) / 72, (dpi*2) / 72))
            pix.save(image_large_filename, "png")

        # close the PDF file
        pdf_file.close()

        return pageNumber

if __name__ == "__main__":
    root = tk.Tk()
    converter = PDFtoPNGConverter(root)
    root.mainloop()
