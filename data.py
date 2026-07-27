class Urls:
    BASE_URL = "https://stellarburgers.education-services.ru"
    
    # Ручки пользователя
    CREATE_USER = f"{BASE_URL}/api/auth/register"
    LOGIN_USER = f"{BASE_URL}/api/auth/login"
    USER_DATA = f"{BASE_URL}/api/auth/user"  # GET, PATCH, DELETE
    
    # Ручки заказов и ингредиентов
    ORDERS = f"{BASE_URL}/api/orders"
    INGREDIENTS = f"{BASE_URL}/api/ingredients"


class ResponseMessages:
    USER_ALREADY_EXISTS = "User already exists"
    REQUIRED_FIELDS_MISSING = "Email, password and name are required fields"
    INVALID_CREDENTIALS = "email or password are incorrect"
    UNAUTHORIZED = "You should be authorised"
    INGREDIENTS_REQUIRED = "Ingredient ids must be provided"