import os
from gtts import gTTS
import PyPDF2
import re
import tempfile
import shutil

# Function to extract text from PDF
def extract_text_from_pdf(pdf_path):
    text = ""
    with open(pdf_path, "rb") as pdf_file:
        reader = PyPDF2.PdfReader(pdf_file)
        for page_num in range(len(reader.pages)):
            page = reader.pages[page_num]
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

# Function to clean and split text into safe chunks
def split_text(text, max_length=150):
    text = re.sub(r'\s+', ' ', text)  # remove extra whitespace/newlines
    words = text.split()
    chunks, current_chunk = [], ""

    for word in words:
        if len(current_chunk) + len(word) + 1 <= max_length:
            current_chunk += " " + word
        else:
            if current_chunk.strip():
                chunks.append(current_chunk.strip())
            current_chunk = word
    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks

# Path to your book (PDF file)
pdf_path = "C:\\Users\\Lenovo\\Downloads\\Life3.0.pdf"

# Extract text
book_text = extract_text_from_pdf(pdf_path)

# Split into smaller chunks
chunks = split_text(book_text, max_length=150)

# Create output folder
output_folder = "audio_chunks"
os.makedirs(output_folder, exist_ok=True)

# Convert each chunk to speech safely
for i, chunk in enumerate(chunks, start=1):
    try:
        tts = gTTS(text=chunk, lang="en")
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        temp_file.close()
        tts.save(temp_file.name)

        # Check file size (skip corrupted/empty files)
        if os.path.getsize(temp_file.name) > 1000:  # >1KB = valid file
            filename = os.path.join(output_folder, f"chunk_{i}.mp3")
            shutil.move(temp_file.name, filename)
            print(f" Saved {filename}")
        else:
            print(f" Skipped corrupted file for chunk {i}")
            os.remove(temp_file.name)

    except Exception as e:
        print(f" Error on chunk {i}: {e}")

print("\n All valid chunks saved inside 'audio_chunks' folder.")
