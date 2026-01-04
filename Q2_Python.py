# Q2_Python.py
width = float(input("Enter Width : "))
height = float(input("Enter Height : "))

area = width * height
perimeter = 2 * (width + height)

# ใช้การแสดงผลแบบจัดการทศนิยม (ถ้าเป็นเลขตัวเต็มจะแสดงผลสวยงาม)
print(f"Area: {area:g}")
print(f"Perimeter: {perimeter:g}")