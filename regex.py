import re

class EmailExtractor:

    def extract_emails(self):
        file = open("input.txt", "r")
        text = file.read()
        file.close()

        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

        emails = re.findall(pattern, text)

        print("Valid Email Addresses:")

        for email in emails:
            print(email)


obj = EmailExtractor()
obj.extract_emails()