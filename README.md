🖼️ Image Steganography

A simple image steganography application built with Python, Streamlit, Pillow, and Stegano.

This project allows you to hide one image inside another image and later extract the hidden image using LSB (Least Significant Bit) steganography.

✨ Features

* 🖼️ Hide a secret image inside a cover image
* 🔍 Reveal the hidden image
* 📥 Download the extracted image
* 🎨 Simple and interactive Streamlit interface
* 🔐 Uses LSB steganography

🛠️ Technologies

* Python
* Streamlit
* Pillow (PIL)
* Stegano

📂 Project Structure

Image-Steganography/
│
├── src/
│   └── pic_in_pic.py
│
├── .gitignore
└── README.md

🚀 Installation

Clone the repository:

git clone https://github.com/codebyheykity/Image-Steganography.git

Install the required libraries:

pip install streamlit pillow stegano

▶️ Run the Application

Run the following command:

streamlit run src/pic_in_pic.py

The application will open in your browser.

🧠 How It Works

The application uses LSB (Least Significant Bit) steganography to hide the data of a secret image inside a cover image.

The process works like this:

Cover Image + Secret Image
          ↓
      LSB Encoding
          ↓
     Stego Image
          ↓
      LSB Decoding
          ↓
     Secret Image

📌 How to Use

Hide an Image

1. Select Hide pic from the sidebar.
2. Upload a PNG cover image.
3. Upload a PNG secret image.
4. The application hides the secret image inside the cover image.
5. The resulting stego image can be saved and used for extraction.

Reveal an Image

1. Select Reveal pic from the sidebar.
2. Upload the stego image.
3. Click Extract!
4. The hidden image will be extracted.
5. Download the revealed image.

⚠️ Notes

* Only PNG images are supported.
* The cover image needs enough capacity to store the secret image.
* The image/ directory is ignored by Git because it contains generated image files.

🎯 Purpose

This project was created as a hands-on practice project to learn and experiment with:

* Python file handling
* Image processing with Pillow
* Streamlit
* LSB steganography
* Encoding and decoding binary image data

⸻

Made with Python 🐍 and a little bit of steganography magic 🔐
