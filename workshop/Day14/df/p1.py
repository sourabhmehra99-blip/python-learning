try:
    with open (r"C:\Users\soura\repos\python-learning\workshop\hii.txt") as file:
       print(file.read())

except FileNotFoundError as e:
    print("File not found",e)
except:
    print("Unkown error")

finally:
    print("code line run ")

