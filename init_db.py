from pymongo import MongoClient

def init_db():
    client = MongoClient("mongodb://localhost:27017/")
    db = client['employee_management_system']
    
    # Check if data already exists
    if db.employees.count_documents({}) > 0:
        print("Database already initialized.")
        return

    # Initial Data from script.js
    employees = [
        { "id": 1, "name": "Admin", "email": "admin@em.com", "password": "123", "role": "admin", "position": "Manager", "department": "Admin", "contact": "+1 404-233-7931", "hireDate": "2019-06-06", "salary": 5000 },
        { "id": 2, "name": "Sanjay", "email": "sanjay@gmail.com", "password": "123", "role": "user", "position": "Frontend Developer", "department": "Engineering", "contact": "+1 404-233-7932", "hireDate": "2019-01-01", "salary": 3000 },
        { "id": 3, "name": "Sarah Connor", "email": "sarah@me.com", "password": "123", "role": "user", "position": "Backend Developer", "department": "Engineering", "contact": "+1 404-233-7933", "hireDate": "2020-05-15", "salary": 3500 },
        { "id": 4, "name": "John Doe", "email": "john@me.com", "password": "123", "role": "user", "position": "UI Designer", "department": "Design", "contact": "+1 404-233-7934", "hireDate": "2021-02-10", "salary": 2800 },
        { "id": 5, "name": "Mike Ross", "email": "mike@me.com", "password": "123", "role": "user", "position": "Legal Counsel", "department": "Legal", "contact": "+1 404-233-7935", "hireDate": "2022-11-01", "salary": 4000 },
        { "id": 6, "name": "Harvey Specter", "email": "harvey@me.com", "password": "123", "role": "user", "position": "Director", "department": "Management", "contact": "+1 404-233-7936", "hireDate": "2018-08-20", "salary": 6000 },
        { "id": 7, "name": "Donna Paulsen", "email": "donna@me.com", "password": "123", "role": "user", "position": "COO", "department": "Management", "contact": "+1 404-233-7937", "hireDate": "2018-09-10", "salary": 5500 },
        { "id": 8, "name": "Louis Litt", "email": "louis@me.com", "password": "123", "role": "user", "position": "Senior Partner", "department": "Legal", "contact": "+1 404-233-7938", "hireDate": "2019-03-12", "salary": 4500 },
        { "id": 9, "name": "Rachel Zane", "email": "rachel@me.com", "password": "123", "role": "user", "position": "Paralegal", "department": "Legal", "contact": "+1 404-233-7939", "hireDate": "2021-06-22", "salary": 3200 },
        { "id": 10, "name": "Jim Halpert", "email": "jim@me.com", "password": "123", "role": "user", "position": "Sales Representative", "department": "Sales", "contact": "+1 404-233-7940", "hireDate": "2020-10-05", "salary": 3100 },
        { "id": 11, "name": "Pam Beesly", "email": "pam@me.com", "password": "123", "role": "user", "position": "Receptionist", "department": "Admin", "contact": "+1 404-233-7941", "hireDate": "2021-01-15", "salary": 2500 },
        { "id": 12, "name": "Dwight Schrute", "email": "dwight@me.com", "password": "123", "role": "user", "position": "Assistant Regional Manager", "department": "Sales", "contact": "+1 404-233-7942", "hireDate": "2017-04-01", "salary": 3800 }
    ]
    
    db.employees.insert_many(employees)
    print(f"Initialized with {len(employees)} employees.")

if __name__ == "__main__":
    init_db()
