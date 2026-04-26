from MyQR import myqr
import os

with open('/Users/arghyadey/Desktop/hackathon 2.0/student_att/student.txt', 'r') as f:
    lines = [line.strip() for line in f if line.strip()]

print(lines)

for i, name in enumerate(lines):
    myqr.run(
        name,
        level='H',
        version=1,
        save_name=f"qr_{i}.jpg",
        save_dir="/Users/arghyadey/Desktop/hackathon 2.0/student_att/qrcodes"
    )