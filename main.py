
from fsfa import FSFA


def main():
    print("=" * 45)
    print("  FSFA - Regular Expression Matcher")
    print("=" * 45)

    pattern = input("\nEnter Regular Expression: ")
    text = input("Enter Input Text: ")

    try:
        matcher = FSFA(pattern, text)
        results = matcher.search()

        print("\n--- Pattern Analysis ---")
        print("Prefix:", matcher.prefix)
        print("Suffix:", matcher.suffix)
        print("Forbidden character:", matcher.forbidden)

        print("\n--- Matching Results ---")

        if results:
            for number, match in enumerate(results, start=1):
                print(f"\nMatch {number}:")
                print("Matched text:", match["matched_text"])
                print("Start position:", match["start"])
                print("End position:", match["end"])
        else:
            print("No matches found.")

        print("\nTotal matches:", len(results))

    except ValueError as error:
        print("\nError:", error)


if __name__ == "__main__":
    main()
