import re

class LogCleaner:

    def clean(self, message):

        message = re.sub(r'^\S+', '<USER>', message)
        message = re.sub(r'on\s+\S+', 'on <REPO>', message)
        message = re.sub(r'\d+', '<NUM>', message)

        return message


# Test
if __name__ == "__main__":

    cleaner = LogCleaner()

    msg = "Harshini123 performed PushEvent on tensorflow/tensorflow"

    print("Original :", msg)
    print("Cleaned  :", cleaner.clean(msg))