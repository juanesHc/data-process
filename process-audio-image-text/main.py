from audioProcess import audioAnalysis
from imageProcess import imageAnalysis
from textProcess import textAnalysis
from imageText import imageTextAnalysis

def main():
    print("Welcome to Analysis App")

    validation = True
    while validation:
        print(
            """
        1. Audio Analysis
        2. Image Analysis
        3. Text Analysis
        4. Image-Text Analysis
        5. Exit

        """
        )
        try:
            choice = int(input("Choose a number : "))
            match choice:
                case 1:
                    audioAnalysis()
                case 2:
                    imageAnalysis()
                case 3:
                    textAnalysis()
                case 4:
                    imageTextAnalysis()
                case 5:
                    print("Exiting program. Goodbye!")
                    validation = False
                case _:
                    print("Please choose a valid number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter only numbers from 1 to 5.")
        except KeyboardInterrupt:
            print("\nProgram terminated by user.")
        except Exception as e:
            print(f"ERROR {e}")


if __name__ == "__main__":
    main()
