import pyperclip
import time
from datetime import datetime
import win32clipboard
from PIL import Image
import io

outputFile = "history.txt"
lastText = pyperclip.paste()
history = []

def UpdateOutput(newContent):
    try:
        with open(outputFile, "r") as input:
            content = input.read()
    except FileNotFoundError:
        content = ""
    with open(outputFile, "w") as output:
        output.write(newContent + content)
        
def DetermineClipboard():
    win32clipboard.OpenClipboard()
    try:
        if win32clipboard.IsClipboardFormatAvailable(win32clipboard.CF_UNICODETEXT): # Text
            data = win32clipboard.GetClipboardData(win32clipboard.CF_UNICODETEXT)
            return ("text", data.strip())
        if win32clipboard.IsClipboardFormatAvailable(win32clipboard.CF_HDROP): # File
            files = win32clipboard.GetClipboardData(win32clipboard.CF_HDROP)
            return ("files", files)
        if win32clipboard.IsClipboardFormatAvailable(win32clipboard.CF_DIB): # Image data
            dib_data = win32clipboard.GetClipboardData(win32clipboard.CF_DIB)
            image = Image.open(io.BytesIO(dib_data))
            return ("image", image)
        return ("unknown", None) # Unknown data??
    except Exception as e:
        return ("Error", str(e))
    finally:
        win32clipboard.CloseClipboard()

ctype, data = DetermineClipboard()
if ctype == "text":
    print("It's text!")
elif ctype == "files":
    print("It's a file or files!")
elif ctype == "image":
    print("It's an image!")
else:
    print("I'm not sure what this is!")

# while True:
#     currentText = pyperclip.paste()
#     if currentText != lastText:
#         print("\n---\nNew clipboard content detected!")
#         print(currentText)
#         timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#         entry = f"---\n[{timestamp}] \n {currentText}\n"
#         history.append(entry)
#         UpdateOutput(entry)
#         lastText = currentText
#     time.sleep(1)