import re

print("=" * 50)
print("📧 SMART EMAIL EXTRACTOR")
print("=" * 50)

# Read the file
with open("input.txt", "r") as file:
    content = file.read()

# Regex pattern for emails
pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

# Extract emails
emails = re.findall(pattern, content)

# Remove duplicates
unique_emails = list(set(emails))

# Save emails to output file
with open("extracted_emails.txt", "w") as output:
    for email in unique_emails:
        output.write(email + "\n")

print("\n✅ Email Extraction Completed Successfully!")
print(f"📌 Total Unique Emails Found: {len(unique_emails)}")

print("\n📧 Extracted Emails:")
for email in unique_emails:
    print("➡", email)

print("\n📁 Saved to extracted_emails.txt")