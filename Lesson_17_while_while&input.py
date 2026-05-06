"""
03.05.2026
PYTHON LESSONS
Lesson_17_INPUT_and_WHILE
Otabek Nuraliyev
"""
#sign
print("Sonning kvadratini hisoblaymiz")
savol = "Sonning qiymatini kiriting (dasturni to'xtatish uchun 'exit' deb yozing)>>> "
ishora = True
while ishora:
    qiymat = input(savol)
    if qiymat == "exit":
        ishora=False
    else: 
        print(float(qiymat)**2)
print("Dastur tugadi")