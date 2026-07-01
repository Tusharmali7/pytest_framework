import configparser

config = configparser.RawConfigParser()
config.read('.\\configurations\\config.ini')

class Read_Config:
    @staticmethod
    def read_admin_url():
        url = config.get('admin login info', 'admin_url')
        return url

    @staticmethod
    def read_username():
        username = config.get('admin login info', 'username')
        return username

    @staticmethod
    def read_password():
        password = config.get('admin login info', 'password')
        return password

    @staticmethod
    def read_invalid_username():
        invalid_username = config.get('admin login info', 'invalid_username')
        return invalid_username