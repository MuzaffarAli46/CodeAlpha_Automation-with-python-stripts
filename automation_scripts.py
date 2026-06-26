import re 
with open(r"C:\Users\Muzaffar\OneDrive/Documents\raw_txt.txt", "r") as file:

    contents = file.read()

email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
emails = re.findall(email_pattern,contents)

output_path = r"C:\Users\Muzaffar\OneDrive\Documents\extract_email.txt"

with open(output_path, "w") as file:
    
    for email in emails:
        
        file.write(email + "\n")

print(f"done! Total {len(emails)} emails extract")

