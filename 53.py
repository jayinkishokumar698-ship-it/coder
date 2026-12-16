student_data = { 'id1':{'name': 'Alice', 'class': 'V', 'subject': 'Computer Science'}, 'id2': {'name': 'Bob', 'class': 'VI', 'subject': 'Mathematics'} }

result = {}

seen_keys = []

for student_id, details in student_data.items():
    unique_key = (
        tuple(details['name']),
        tuple(details['class']),
        tuple(details['subject'])
    )
    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details

for student_id, details in result.items():
    print(f"ID: {student_id}, Info: {details}")