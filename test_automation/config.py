class TestConfig:
    BASE_URL = 'https://www.saucedemo.com/'
    VALID_USERNAME = 'standard_user'
    LOCKED_OUT_USER = 'locked_out_user'
    PERFORMANCE_GLITCH_USER = 'performance_glitch_user'
    PASSWORD = 'secret_sauce'
    INVALID_PASSWORD = 'invalid_password'
    
    # Timeouts
    ELEMENT_TIMEOUT = 10
    PAGE_LOAD_TIMEOUT = 20
    
    # Test Data
    ERROR_MESSAGES = {
        'locked_out': 'Epic sadface: Sorry, this user has been locked out.',
        'invalid_credentials': 'Epic sadface: Username and password do not match any user in this service',
        'empty_username': 'Epic sadface: Username is required',
        'empty_password': 'Epic sadface: Password is required'
    }
