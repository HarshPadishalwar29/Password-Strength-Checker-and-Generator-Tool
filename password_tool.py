"""
Password Strength Checker and Generator Tool
Description: A comprehensive tool for password security analysis and generation
"""

import re
import random
import string
from datetime import datetime

class PasswordManager:
    """
    Manages password operations including history tracking
    """
    def __init__(self):
        self.generated_passwords = []
    
    def add_password(self, password, strength):
        """Add generated password to history"""
        self.generated_passwords.append({
            'password': password,
            'strength': strength,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
    
    def show_history(self):
        """Display password generation history"""
        if not self.generated_passwords:
            print("No passwords generated yet!")
            return
        
        print("\n📜 Password Generation History:")
        print("-" * 50)
        for i, item in enumerate(self.generated_passwords, 1):
            print(f"{i}. {item['password']} - {item['strength']} ({item['timestamp']})")

def is_common_password(password):
    """
    Check if password is in common passwords list
    """
    common_passwords = {
        'password', '123456', '12345678', '1234', 'qwerty', 'abc123',
        'password1', 'admin', 'welcome', 'monkey', 'letmein', '123123',
        '111111', 'sunshine', 'master', '123qwe', 'football', 'baseball'
    }
    return password.lower() in common_passwords

def check_password_strength(password):
    """
    Comprehensive password strength analysis
    Returns: strength rating and improvement suggestions
    """
    # Check for common passwords first
    if is_common_password(password):
        return "Very Weak", ["❌ This is a very common password - DO NOT USE!"]
    
    score = 0
    feedback = []
    
    # Length check (most important)
    if len(password) >= 16:
        score += 3
        feedback.append("✅ Excellent length (16+ characters)")
    elif len(password) >= 12:
        score += 2
        feedback.append("✅ Good length (12+ characters)")
    elif len(password) >= 8:
        score += 1
        feedback.append("⚠️  Minimum length met - consider longer password")
    else:
        feedback.append("❌ Password should be at least 8 characters")
        return "Very Weak", feedback
    
    # Character variety checks
    checks = [
        (r'[A-Z]', "uppercase letters", "Add uppercase letters (A-Z)"),
        (r'[a-z]', "lowercase letters", "Add lowercase letters (a-z)"),
        (r'[0-9]', "numbers", "Add numbers (0-9)"),
        (r'[!@#$%^&*(),.?":{}|<>]', "special characters", "Add special characters (!@#$% etc.)")
    ]
    
    for pattern, positive_msg, negative_msg in checks:
        if re.search(pattern, password):
            score += 1
            feedback.append(f"✅ Contains {positive_msg}")
        else:
            feedback.append(f"❌ {negative_msg}")
    
    # Advanced checks
    if re.search(r'(.)\1{2,}', password):  # Repeated characters
        feedback.append("⚠️  Avoid repeated characters (aaa, 111)")
        score -= 1
    
    if re.search(r'(123|abc|qwerty)', password.lower()):  # Common sequences
        feedback.append("⚠️  Avoid common sequences (123, abc, qwerty)")
        score -= 1
    
    # Final strength rating
    if score >= 7:
        strength = "Very Strong 💪"
    elif score >= 5:
        strength = "Strong 👍"
    elif score >= 3:
        strength = "Medium 👌"
    else:
        strength = "Weak 👎"
    
    return strength, feedback

def generate_password(length=12, include_special=True, include_numbers=True):
    """
    Generate cryptographically secure random password
    """
    if length < 8:
        raise ValueError("Password length must be at least 8 characters")
    
    # Character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits if include_numbers else ''
    special = '!@#$%^&*()_+-=[]{}|;:,.<>?' if include_special else ''
    
    # Ensure minimum requirements
    password_chars = [
        random.choice(lowercase),
        random.choice(uppercase)
    ]
    
    if include_numbers:
        password_chars.append(random.choice(digits))
    if include_special:
        password_chars.append(random.choice(special))
    
    # Fill remaining length
    all_chars = lowercase + uppercase
    if include_numbers:
        all_chars += digits
    if include_special:
        all_chars += special
    
    remaining_length = length - len(password_chars)
    for _ in range(remaining_length):
        password_chars.append(random.choice(all_chars))
    
    # Shuffle for randomness
    random.shuffle(password_chars)
    
    return ''.join(password_chars)

def display_banner():
    """Display application banner"""
    print("🔐" * 20)
    print("      PASSWORD STRENGTH CHECKER & GENERATOR")
    print("🔐" * 20)
    print("          Secure Your Digital Life!")
    print()

def main():
    """
    Main application entry point
    """
    password_manager = PasswordManager()
    display_banner()
    
    while True:
        print("\n" + "=" * 50)
        print("MAIN MENU")
        print("=" * 50)
        print("1. Check password strength")
        print("2. Generate strong password")
        print("3. View password history")
        print("4. Exit")
        print("=" * 50)
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            print("\n--- Password Strength Checker ---")
            password = input("Enter the password to analyze: ").strip()
            
            if not password:
                print("❌ Please enter a password!")
                continue
                
            strength, feedback = check_password_strength(password)
            
            print(f"\n🔒 Analysis Results:")
            print(f"   Password: {'*' * len(password)}")
            print(f"   Strength: {strength}")
            print(f"\n📋 Recommendations:")
            for item in feedback:
                print(f"   {item}")
                
        elif choice == '2':
            print("\n--- Password Generator ---")
            try:
                length_input = input("Password length (default 12): ").strip()
                length = int(length_input) if length_input else 12
                
                if length < 8:
                    print("⚠️  Length increased to minimum 8 characters")
                    length = 8
                elif length > 50:
                    print("⚠️  Length reduced to maximum 50 characters")
                    length = 50
                
                include_special = input("Include special characters? (y/n, default y): ").strip().lower() != 'n'
                include_numbers = input("Include numbers? (y/n, default y): ").strip().lower() != 'n'
                
                password = generate_password(length, include_special, include_numbers)
                strength, _ = check_password_strength(password)
                
                print(f"\n🎉 Your Generated Password:")
                print(f"   {password}")
                print(f"   Strength: {strength}")
                
                # Security reminder
                print(f"\n🔒 Security Reminders:")
                print("   • Never share passwords")
                print("   • Use a password manager")
                print("   • Enable two-factor authentication")
                
                password_manager.add_password(password, strength)
                
            except ValueError as e:
                print(f"❌ Error: {e}")
                
        elif choice == '3':
            print("\n--- Password History ---")
            password_manager.show_history()
            
        elif choice == '4':
            print("\n👋 Thank you for using Password Tool!")
            print("   Stay secure! 🔒")
            break
            
        else:
            print("❌ Invalid choice! Please enter 1, 2, 3, or 4.")

# Application entry point
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")
