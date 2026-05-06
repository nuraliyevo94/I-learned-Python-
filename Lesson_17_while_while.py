"""
03.05.2026
PYTHON LESSONS
Lesson_17_INPUT_and_WHILE
Otabek Nuraliyev
"""
#while va input
print("Sonning kvadratini hisoblaymiz")
savol = "Sonning qiymatini kiriting (dasturni to'xtatish uchun 'exit' deb yozing)>>> "
qiymat =''
while qiymat != "exit":
    qiymat = input(savol)
    if qiymat != "exit":
        print(float(qiymat)**2)
print("Dastur tugadi")