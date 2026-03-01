import logging

class LogMaker:
    @staticmethod
    def log_generate():
        logging.basicConfig(filename="./logs/nopcommerce.log",force=True)
        logger=logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger
6
