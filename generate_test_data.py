import csv
import random

# Sample data for generating random values
first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda", "William", "Elizabeth"]
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez"]
email_domains = ["gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "example.com"]

def generate_random_phone():
    """Generate a random phone number in format XXX-XXX-XXXX"""
    return f"{random.randint(200, 999)}-{random.randint(200, 999)}-{random.randint(1000, 9999)}"

def generate_random_email(first_name, last_name):
    """Generate a random email address"""
    domain = random.choice(email_domains)
    return f"{first_name.lower()}.{last_name.lower()}@{domain}"

def generate_test_data(num_rows=10):
    """Generate random test data and write to CSV"""
    with open('test_data.csv', 'w', newline='') as csvfile:
        fieldnames = ['Name', 'Age', 'Email', 'Phone']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        
        for _ in range(num_rows):
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            full_name = f"{first_name} {last_name}"
            age = random.randint(18, 80)
            email = generate_random_email(first_name, last_name)
            phone = generate_random_phone()
            
            writer.writerow({
                'Name': full_name,
                'Age': age,
                'Email': email,
                'Phone': phone
            })
    
    print(f"Successfully generated test_data.csv with {num_rows} rows!")

if __name__ == "__main__":
    generate_test_data(10)
