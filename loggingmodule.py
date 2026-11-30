import logging

class LoggingExample:

    def perform_operations(self):

        # Configure logging
        logging.basicConfig(
            filename="program.log",
            level=logging.DEBUG,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )

        logging.debug("This is a debug message.")
        logging.info("Program execution started.")
        logging.warning("This is a warning message.")

        try:
            a = 10
            b = 0
            result = a / b

        except ZeroDivisionError:
            logging.exception("An exception occurred.")

        logging.info("Program execution completed.")

        print("Logging operations completed.")


obj = LoggingExample()
obj.perform_operations()