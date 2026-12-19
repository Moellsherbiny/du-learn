"""Seed a complete Arabic Python course for local testing.


Optionally choose the course owner:
    $env:SEED_TEACHER_EMAIL = "teacher@example.com"
"""

import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")
django.setup()

from django.db import transaction

from apps.accounts.models import User
from apps.assessments.models import Assessment, Choice, Question
from apps.courses.models import Course, CourseSection
from apps.lessons.models import Lesson, LessonContent


# ---------------------------------------------------------------------------
# VIDEO LINKS
#
# Paste the YouTube EMBED URLs here in the exact order below.
# Example: https://www.youtube.com/embed/VIDEO_ID
# Do not use a normal YouTube watch URL.
# ---------------------------------------------------------------------------

VIDEO_URLS = [
    "https://www.youtube.com/embed/PBo_7cvzFWA",  # 1. Requirements for learning Python
    "https://www.youtube.com/embed/mjkVxoRR6xc",  # 2. Install Python, VS Code, and run the first program
    "https://www.youtube.com/embed/KEjk4Q8cLL8",  # 3. Run Python files and understand common errors
    "https://www.youtube.com/embed/gQxch0k9B0E",  # 4. Variables and data types in Python
    "https://www.youtube.com/embed/JV6Gv6-kaYg",  # 5. A simple calculator with input and operators
    "https://www.youtube.com/embed/Iczi2XD2Lus",  # 6. Conditions: if, elif, else
    "https://www.youtube.com/embed/EgwCjNCx_v4",  # 7. Lists in Python
    "https://www.youtube.com/embed/b4AEoHvCD_A",  # 8. Functions in Python
    "https://www.youtube.com/embed/LRDoTMlz4X4",  # 9. Final project: student grade calculator
]


COURSE = {
    "title": "تعلم Python للمبتدئين",
    "slug": "python-for-beginners-ar",
    "description": "دورة عربية عملية لتعلم أساسيات لغة Python، من تثبيت الأدوات إلى بناء مشروع صغير.",
    "sections": [
        {
            "title": "تجهيز بيئة البرمجة",
            "description": "إعداد الأدوات اللازمة لكتابة وتشغيل برامج Python.",
            "lessons": [
                {
                    "title": "متطلبات تعلم Python",
                    "description": "التعرف على الأدوات الأساسية التي تحتاجها للبدء.",
                    "type": "VIDEO",
                    "duration": 360,
                    "content": VIDEO_URLS[0],
                },
                {
                    "title": "تثبيت Python وVS Code",
                    "description": "تثبيت Python ومحرر الأكواد وكتابة أول برنامج.",
                    "type": "VIDEO",
                    "duration": 600,
                    "content": VIDEO_URLS[1],
                },
                {
                    "title": "التأكد من نجاح التثبيت",
                    "description": "التحقق من الإصدار وتشغيل ملف Python بسيط.",
                    "type": "TEXT",
                    "duration": 300,
                    "content": """بعد تثبيت Python، افتح موجه الأوامر أو Terminal واكتب:

python --version

إذا ظهر رقم إصدار Python، فهذا يعني أن التثبيت نجح. أنشئ بعد ذلك ملفًا باسم hello.py واكتب داخله:

print("مرحبًا بالعالم")

شغّل الملف من Terminal باستخدام الأمر:

python hello.py

إذا لم يعمل أمر python، تأكد من اختيار خيار Add Python to PATH أثناء التثبيت، ثم أعد فتح Terminal.""",
                },
                {
                    "title": "تشغيل الملفات وفهم الأخطاء",
                    "description": "تشغيل البرامج والتعرف على رسائل الخطأ الشائعة.",
                    "type": "VIDEO",
                    "duration": 480,
                    "content": VIDEO_URLS[2],
                },
            ],
            "assessment": {
                "title": "اختبار: تجهيز بيئة البرمجة",
                "type": "QUIZ",
                "time_limit": 10,
                "passing_score": 60,
                "max_attempts": 3,
                "questions": [
                    ("ما الأمر الذي يعرض إصدار Python المثبت؟", "SINGLE_CHOICE", 1, [("python --version", True), ("python install", False), ("run python", False)]),
                    ("ما الامتداد المعتاد لملف Python؟", "SINGLE_CHOICE", 1, [(".py", True), (".html", False), (".jpg", False)]),
                    ("ما الأدوات المفيدة للبدء في Python؟", "MULTIPLE_CHOICE", 2, [("Python 3", True), ("VS Code أو محرر أكواد", True), ("Terminal", True), ("برنامج رسم فقط", False)]),
                    ("يمكن تشغيل ملف hello.py بالأمر python hello.py.", "TRUE_FALSE", 1, [("صحيح", True), ("خطأ", False)]),
                ],
            },
        },
        {
            "title": "أساسيات لغة Python",
            "description": "المتغيرات وأنواع البيانات والإدخال والإخراج والعمليات الحسابية.",
            "lessons": [
                {
                    "title": "المتغيرات وأنواع البيانات",
                    "description": "تخزين القيم النصية والرقمية والمنطقية في Python.",
                    "type": "VIDEO",
                    "duration": 600,
                    "content": VIDEO_URLS[3],
                },
                {
                    "title": "الإدخال والإخراج والعمليات",
                    "description": "استخدام print وinput وإجراء العمليات الحسابية.",
                    "type": "TEXT",
                    "duration": 420,
                    "content": """تستخدم الدالة print لعرض نص أو نتيجة على الشاشة:

print("أهلاً بك")

تستخدم الدالة input للحصول على قيمة من المستخدم:

name = input("اكتب اسمك: ")
print("مرحبًا " + name)

القيمة القادمة من input تكون نصًا. لتحويلها إلى رقم صحيح استخدم int، ولرقم عشري استخدم float:

age = int(input("اكتب عمرك: "))
next_year = age + 1
print(next_year)""",
                },
                {
                    "title": "تطبيق: آلة حاسبة بسيطة",
                    "description": "تطبيق المتغيرات والإدخال والعمليات الحسابية.",
                    "type": "VIDEO",
                    "duration": 660,
                    "content": VIDEO_URLS[4],
                },
            ],
            "assessment": {
                "title": "اختبار: أساسيات Python",
                "type": "QUIZ",
                "time_limit": 12,
                "passing_score": 60,
                "max_attempts": 3,
                "questions": [
                    ("ما الدالة المستخدمة لعرض البيانات على الشاشة؟", "SINGLE_CHOICE", 1, [("print", True), ("input", False), ("len", False)]),
                    ("ما الدالة المستخدمة لقراءة قيمة من المستخدم؟", "SINGLE_CHOICE", 1, [("input", True), ("print", False), ("range", False)]),
                    ("أي من الآتي أنواع بيانات في Python؟", "MULTIPLE_CHOICE", 2, [("str", True), ("int", True), ("bool", True), ("monitor", False)]),
                    ("القيمة التي تعيدها input تكون نصًا بشكل افتراضي.", "TRUE_FALSE", 1, [("صحيح", True), ("خطأ", False)]),
                    ("لتحويل نص رقمي إلى عدد صحيح نستخدم int.", "TRUE_FALSE", 1, [("صحيح", True), ("خطأ", False)]),
                ],
            },
        },
        {
            "title": "التحكم في سير البرنامج",
            "description": "استخدام الشروط والحلقات والقوائم لاتخاذ القرارات وتكرار المهام.",
            "lessons": [
                {
                    "title": "الشروط في Python",
                    "description": "استخدام if وelif وelse لاتخاذ القرارات.",
                    "type": "VIDEO",
                    "duration": 600,
                    "content": VIDEO_URLS[5],
                },
                {
                    "title": "الحلقات التكرارية",
                    "description": "استخدام for وwhile لتكرار التعليمات.",
                    "type": "TEXT",
                    "duration": 420,
                    "content": """تستخدم حلقة for عندما تريد التكرار على مجموعة قيم أو عدد معروف من المرات:

for number in range(1, 6):
    print(number)

تستخدم حلقة while عندما يستمر التكرار ما دام الشرط صحيحًا:

count = 1
while count <= 3:
    print(count)
    count = count + 1

احرص على تغيير قيمة الشرط داخل while حتى لا تصبح الحلقة لا نهائية.""",
                },
                {
                    "title": "القوائم في Python",
                    "description": "تخزين عدة قيم والتعامل معها باستخدام القوائم.",
                    "type": "VIDEO",
                    "duration": 600,
                    "content": VIDEO_URLS[6],
                },
            ],
            "assessment": {
                "title": "اختبار: الشروط والحلقات والقوائم",
                "type": "QUIZ",
                "time_limit": 12,
                "passing_score": 60,
                "max_attempts": 3,
                "questions": [
                    ("ما الكلمة المستخدمة لبدء شرط في Python؟", "SINGLE_CHOICE", 1, [("if", True), ("for", False), ("def", False)]),
                    ("ما الحلقتان التكراريتان الشائعتان في Python؟", "MULTIPLE_CHOICE", 2, [("for", True), ("while", True), ("print", False), ("input", False)]),
                    ("متى تستخدم while؟", "SINGLE_CHOICE", 1, [("عندما يستمر التكرار ما دام الشرط صحيحًا", True), ("لطباعة نص مرة واحدة فقط", False), ("لتعريف دالة", False)]),
                    ("يمكن للقائمة أن تخزن أكثر من قيمة.", "TRUE_FALSE", 1, [("صحيح", True), ("خطأ", False)]),
                    ("يجب تحديث قيمة شرط while عند الحاجة لتجنب حلقة لا نهائية.", "TRUE_FALSE", 1, [("صحيح", True), ("خطأ", False)]),
                ],
            },
        },
        {
            "title": "الدوال والمشروع النهائي",
            "description": "تنظيم الكود باستخدام الدوال وتطبيق المفاهيم في مشروع عملي.",
            "lessons": [
                {
                    "title": "الدوال في Python",
                    "description": "إنشاء دوال قابلة لإعادة الاستخدام باستخدام def.",
                    "type": "VIDEO",
                    "duration": 600,
                    "content": VIDEO_URLS[7],
                },
                {
                    "title": "كتابة كود منظم",
                    "description": "استخدام أسماء واضحة وتقسيم المشروع إلى دوال صغيرة.",
                    "type": "TEXT",
                    "duration": 360,
                    "content": """الدالة هي مجموعة أوامر لها اسم. نعرّفها باستخدام def:

def greet(name):
    print("مرحبًا " + name)

greet("سارة")

اجعل اسم الدالة واضحًا، مثل calculate_total أو show_menu. من الأفضل أن تؤدي كل دالة مهمة واحدة فقط. هذا يجعل مشروعك أسهل في القراءة والاختبار والتعديل.""",
                },
                {
                    "title": "مشروع: حاسبة درجات الطلاب",
                    "description": "بناء مشروع صغير يستخدم الإدخال والشروط والدوال.",
                    "type": "VIDEO",
                    "duration": 720,
                    "content": VIDEO_URLS[8],
                },
            ],
            "assessment": {
                "title": "الاختبار النهائي: Python للمبتدئين",
                "type": "EXAM",
                "time_limit": 20,
                "passing_score": 70,
                "max_attempts": 2,
                "questions": [
                    ("ما الكلمة المستخدمة لتعريف دالة في Python؟", "SINGLE_CHOICE", 1, [("def", True), ("function", False), ("define", False)]),
                    ("أي مفاهيم يمكن استخدامها في حاسبة درجات الطلاب؟", "MULTIPLE_CHOICE", 2, [("input", True), ("الشروط", True), ("الدوال", True), ("تغيير نظام التشغيل", False)]),
                    ("الفائدة من الدوال هي تنظيم الكود وإعادة استخدامه.", "TRUE_FALSE", 1, [("صحيح", True), ("خطأ", False)]),
                    ("أي اسم أفضل لدالة تحسب متوسط الدرجات؟", "SINGLE_CHOICE", 1, [("calculate_average", True), ("x", False), ("thing", False)]),
                    ("من الجيد اختبار المشروع بقيم مختلفة قبل اعتباره منتهيًا.", "TRUE_FALSE", 1, [("صحيح", True), ("خطأ", False)]),
                    ("ما الترتيب الجيد لبناء مشروع صغير؟", "SINGLE_CHOICE", 1, [("فهم المشكلة ثم التخطيط ثم البرمجة والاختبار", True), ("كتابة كود عشوائي ثم التخطيط", False), ("حذف الملفات ثم الاختبار", False)]),
                ],
            },
        },
    ],
}


def get_teacher():
    teachers = User.objects.filter(role=User.Role.TEACHER).order_by("id")
    email = os.getenv("SEED_TEACHER_EMAIL")
    selected = teachers.filter(email=email).first() if email else teachers.first()
    if not selected:
        raise RuntimeError("Create a TEACHER user first, or set SEED_TEACHER_EMAIL to an existing teacher.")
    return selected


def save_assessment(course, lesson, data):
    assessment, _ = Assessment.objects.update_or_create(
        course=course,
        lesson=lesson,
        title=data["title"],
        defaults={
            "description": "تقييم لقياس فهم دروس هذا القسم.",
            "type": data["type"],
            "time_limit_minutes": data["time_limit"],
            "passing_score": data["passing_score"],
            "max_attempts": data["max_attempts"],
            "is_published": True,
            "shuffle_questions": False,
            "shuffle_choices": False,
        },
    )
    for order, (text, question_type, points, choices) in enumerate(data["questions"], start=1):
        question, _ = Question.objects.update_or_create(
            assessment=assessment,
            order=order,
            defaults={
                "text": text,
                "type": question_type,
                "points": points,
                "explanation": "راجع الدرس المرتبط بهذا السؤال ثم حاول مرة أخرى.",
            },
        )
        Choice.objects.filter(question=question).delete()
        Choice.objects.bulk_create(
            [
                Choice(question=question, text=choice_text, is_correct=is_correct, order=choice_order)
                for choice_order, (choice_text, is_correct) in enumerate(choices, start=1)
            ]
        )


@transaction.atomic
def seed_course():
    owner = get_teacher()
    course, _ = Course.objects.update_or_create(
        slug=COURSE["slug"],
        defaults={
            "teacher": owner,
            "title": COURSE["title"],
            "description": COURSE["description"],
            "category": Course.Category.BACKEND,
            "visibility": Course.Visibility.PUBLIC,
        },
    )

    lesson_total = question_total = 0
    for section_order, section_data in enumerate(COURSE["sections"], start=1):
        section, _ = CourseSection.objects.update_or_create(
            course=course,
            order=section_order,
            defaults={
                "title": section_data["title"],
                "description": section_data["description"],
            },
        )
        last_lesson = None
        for lesson_order, lesson_data in enumerate(section_data["lessons"], start=1):
            lesson, _ = Lesson.objects.update_or_create(
                section=section,
                order=lesson_order,
                defaults={
                    "title": lesson_data["title"],
                    "description": lesson_data["description"],
                    "type": lesson_data["type"],
                    "duration_seconds": lesson_data["duration"],
                },
            )
            content, _ = LessonContent.objects.get_or_create(lesson=lesson)
            content.video_url = lesson_data["content"] if lesson_data["type"] == "VIDEO" else ""
            content.text = lesson_data["content"] if lesson_data["type"] == "TEXT" else ""
            content.save(update_fields=["video_url", "text"])
            last_lesson = lesson
            lesson_total += 1

        save_assessment(course, last_lesson, section_data["assessment"])
        question_total += len(section_data["assessment"]["questions"])

    print(f"Seeded course: {course.title}")
    print(f"Teacher: {owner.email}")
    print(f"Sections: {len(COURSE['sections'])} | Lessons: {lesson_total} | Assessments: {len(COURSE['sections'])} | Questions: {question_total}")
    print("Paste YouTube embed links in VIDEO_URLS and run this script again to save them.")


if __name__ == "__main__":
    seed_course()
