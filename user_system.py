
import random

users = {}

#  REGISTER FUNCTION 
def register() -> dict:
    email = input("Please enter your Email Address: ").lower()
    name = input("Please enter your Name: ")
    password = input("Please enter your Password: ")

    # email verification
    if "@" not in email or "." not in email:
        print("Status: Incorrect email. Please try again.")
        return

    # password verification
    if len(password) < 8 or not any(char.isdigit() for char in password):
        print("Status: Password must be at least 8 characters long and contain a digit.")
        return

    # email duplicate check
    for user_data in users.values():
        if user_data["email"] == email:
            print("Status: Email already taken.")
            return

    # generate a unique user ID
    while True:
        generate_user_id = random.randint(1, 2000)
        if generate_user_id not in users:  
            break

    # add the new user
    users[generate_user_id] = {
        "email": email,
        "name": name,
        "password": password,   
        "is_admin": False
    }

    return{"status": "success", "message": "user registered successful", "user_id": generate_user_id}
register()
print(users)

#  LOGIN FUNCTION 
def login() -> dict:
    email = input("Please enter your Email: ").lower()
    password = input("Enter your Password: ")

    for user_id, user_data in users.items():
        if user_data["email"] == email and user_data["password"] == password:
            print("Login successful!")
            return

    return{"Status: Error! Invalid email or password. Please try again."}
login()



#  REMOVE USER FUNCTION 
def remove_user(user_id: int) -> dict:
    if user_id in users:
        del users[user_id]
        return {"status": "success", "message": "User removed successfully"}
    else:
        return {"status": "error", "message": "User not found"}



# Bonus Tasks:
# 1.Implement list_users() → returns all users’ id, email, and name (but never passwords).
# 2. Implement update_password(user_id: int, old_password: str, new_password: str) → validates the old password, applies the same security checks, and updates if valid.

# def list_users() -> list:
#     user_list = []
#     for user_id, user_data in users.items():
#         user_info = {
#             "id": user_id,
#             "email": user_data["email"],
#             "name": user_data["name"]
#         }
#         user_list.append(user_info)
#     return user_list

def list_users() -> list:
    return [{"id": user_id, "email": user["email"], "name": user["name"]} for user_id, user in users.items()]


# BONUS 2: UPDATE PASSWORD

# print(list_users(1))

def update_password(user_id: int, old_password: str, new_password: str) -> dict:
    if user_id not in users:
        return({"status": "error", "message": "user not found"})
    
    if users[user_id]["password"] != old_password:
        return({"status": "error", "message": "old password does not match"})
    
    if len("password") < 8 or not any(char.isdigit() for char in new_password):
        return({"status": "error", "message": "new password must be at least 8 characters long and contain a digit"})
    
    users[user_id]["password"] = new_password
    return({"status": "success", "message": "password updated successfully"})

# print(update_password(1, "oldpass123", "newpass123"))
