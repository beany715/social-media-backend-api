import sqlite3
import hashlib

def register_user(username, password):
    # 1. Connect to our database file
    conn = sqlite3.connect('social_media.db')
    cursor = conn.cursor()

    # 2. Security: Hash the password so it's not readable text
    # This turns 'password123' into a long string of random letters/numbers
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    try:
        # 3. Insert the user into the 'users' table
        cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", 
                       (username, hashed_password))
        
        conn.commit()
        print(f"User {username} created successfully!")
        
    except sqlite3.IntegrityError:
        # This catches if the username already exists (because of our UNIQUE rule)
        print("Error: That username is already taken.")
    
    finally:
        conn.close()

# This is a simple test to see if it works
if __name__ == "__main__":
    register_user("angie_dev", "securePassword123")
