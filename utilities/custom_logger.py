import logging

class Log_Maker:
    @staticmethod
    def log_gen():
        logging.basicConfig(filename=".\\logs\\nopCommerce.log",format='%(asctime)s:%(levelname)s:%(message)s', datefmt='%d/%m/%Y %I:%M:%S %p',force=True)

        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger
