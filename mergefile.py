import os
from pydub import AudioSegment
folder_path = r"C:\Users\Lenovo\Desktop\FiveAbs\audio_chunks"  
output_file = "merged_output.mp3"
files = [f for f in os.listdir(folder_path) if f.endswith(".mp3")]
files.sort()
if not files:
    print("No MP3 files found in the folder!")
else:
    # Start with the first file
    merged = AudioSegment.from_mp3(os.path.join(folder_path, files[0]))

    # Append the rest
    for f in files[1:]:
        merged += AudioSegment.from_mp3(os.path.join(folder_path, f))

    # Export merged file
    merged.export(os.path.join(folder_path, output_file), format="mp3")
    print(f"Merged {len(files)} files into {output_file}")
