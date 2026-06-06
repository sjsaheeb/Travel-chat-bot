from gui import ChatbotGUI


def main():

    try:

        # Start GUI
        ChatbotGUI()

    except Exception as e:

        print("Application Error:")
        print(e)


if __name__ == "__main__":

    main()