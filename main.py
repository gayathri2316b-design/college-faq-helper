path=r"C:\Users\gayat\OneDrive\Documents\college-faq-helper\data\faq.md"
def read_faq(path):

    faq = {}

    with open(path, "r") as file:
        lines = file.readlines()

    current_heading = ""
    answer_lines = []

    for line in lines:

        line = line.strip()

        if line.startswith("##"):

            if current_heading:
                faq[current_heading] = " ".join(answer_lines)

            heading = line.replace("##", "").strip()
            current_heading = heading
            answer_lines = []

        elif line:
            answer_lines.append(line)

    if current_heading:
        faq[current_heading] = " ".join(answer_lines)

    return faq


def display_headings(faq):

    print("\nAvailable FAQ Headings:")

    for heading in faq:
        print(heading)


def search_faq(faq):

    search = input("Enter heading to search: ")

    if search in faq:
        print("Answer:", faq[search])
    else:
        print("Heading not found!")


def display_all(faq):

    for heading, answer in faq.items():
        print("\nHeading:", heading)
        print("Answer:", answer)


# Main program

path = "data/faq.md"

result = read_faq(path)

while True:

    print("\n========== COLLEGE FAQ SYSTEM ==========")
    print("1. Display all FAQ headings")
    print("2. Search FAQ by heading")
    print("3. Display all questions and answers")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_headings(result)

    elif choice == "2":
        search_faq(result)

    elif choice == "3":
        display_all(result)

    elif choice == "4":
        print("Thank you for using College FAQ System!")
        break

    else:
        print("Invalid choice! Please try again.")