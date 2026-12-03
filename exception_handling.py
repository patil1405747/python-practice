#how to create file
file=open("student.text","w")
file.write("name: rahul/n")
print("file created successfully")
file.close()

#how to write data in a file
file=open("student.text","w")
file.write("name:rahul\n")
file.write("age:20\n")
file.write("city:pune\n")
file.write("course:data analytics")
file.close()
print("file created sucessfully")
