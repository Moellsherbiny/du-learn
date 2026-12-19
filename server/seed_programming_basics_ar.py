"""Seed an Arabic programming-basics course.

Run: python seed_programming_basics_ar.py
Optionally choose its owner: $env:SEED_TEACHER_EMAIL = "teacher@example.com"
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
# EDIT CONTENT HERE
#
# Learner-facing content is Arabic. Paste your YouTube EMBED URLs into
# VIDEO_URLS below, in the listed order. Use: https://www.youtube.com/embed/VIDEO_ID
# (Do not use https://www.youtube.com/watch?v=VIDEO_ID.)
# Text lesson content is in each "text" value below.
# ---------------------------------------------------------------------------

# Keep these eight entries in order. Search topics are documented in the
# accompanying instructions, and each index maps to one VIDEO lesson below.
VIDEO_URLS = [
    "",  # 1. What is programming?
    "",  # 2. Problem solving and algorithms
    "",  # 3. Variables in programming
    "",  # 4. Simple applications of variables
    "",  # 5. Conditions / if-else
    "",  # 6. Loops / repetition
    "",  # 7. Functions
    "",  # 8. Simple calculator project
]

COURSE = {
    "title": "أساسيات البرمجة للمبتدئين",
    "slug": "arabic-programming-basics",
    "description": "دورة عربية تمهيدية لفهم البرمجة وحل المشكلات وبناء أول برامج بسيطة.",
    "sections": [
        {
            "title": "مقدمة إلى البرمجة",
            "description": "فهم معنى البرمجة وطريقة تفكير المبرمج.",
            "lessons": [
                ("ما هي البرمجة؟", "فهم دور البرمجة في التطبيقات والمواقع.", "VIDEO", 420, VIDEO_URLS[0]),
                ("كيف يفكر المبرمج؟", "التعرّف على تفكيك المشكلة إلى خطوات.", "TEXT", 300, """البرمجة ليست حفظ أوامر فقط، بل هي طريقة للتفكير وحل المشكلات.

ابدأ بتحديد الهدف، ثم قسّم المشكلة إلى خطوات صغيرة مرتبة. هذه الخطوات تسمى خوارزمية.

الحاسوب ينفذ التعليمات بدقة، لذلك يجب أن تكون خطوات الحل واضحة ومحددة."""),
                ("خطوات حل المشكلة", "تحديد المدخلات والمعالجة والنتائج.", "VIDEO", 480, VIDEO_URLS[1]),
            ],
            "assessment": ("اختبار: مقدمة إلى البرمجة", "QUIZ", 10, 60, 3, [
                ("ما المقصود بالبرمجة؟", "SINGLE_CHOICE", 1, [("كتابة تعليمات للحاسوب لحل مشكلة", True), ("تجميع أجزاء الحاسوب", False), ("تصميم الصور فقط", False)]),
                ("ما الاسم الذي يطلق على الخطوات المنظمة لحل مشكلة؟", "SINGLE_CHOICE", 1, [("الخوارزمية", True), ("الشاشة", False), ("لوحة المفاتيح", False)]),
                ("أي من الآتي يساعد على حل المشكلة برمجيًا؟", "MULTIPLE_CHOICE", 2, [("تحديد الهدف", True), ("تقسيم المشكلة", True), ("اختبار الحل", True), ("التخمين دون فهم", False)]),
                ("يستطيع الحاسوب فهم التعليمات الغامضة كما يفهمها الإنسان.", "TRUE_FALSE", 1, [("صحيح", False), ("خطأ", True)]),
            ]),
        },
        {
            "title": "المتغيرات وأنواع البيانات",
            "description": "تخزين المعلومات والتعامل مع الأنواع الأساسية للبيانات.",
            "lessons": [
                ("المتغيرات في البرمجة", "فهم المتغير باعتباره اسمًا يشير إلى قيمة.", "VIDEO", 540, VIDEO_URLS[2]),
                ("النصوص والأرقام والقيم المنطقية", "التعرّف على أشهر أنواع البيانات.", "TEXT", 360, """المتغير هو اسم نستخدمه لحفظ قيمة. يمكن أن تكون القيمة رقمًا مثل 25، أو نصًا مثل «أحمد»، أو قيمة منطقية مثل صحيح وخطأ.

الأرقام تستخدم في الحساب، والنصوص تستخدم للأسماء والرسائل، والقيم المنطقية تفيد في اتخاذ القرارات.

اختر أسماء واضحة للمتغيرات؛ فالاسم الجيد يجعل الكود أسهل قراءة وصيانة."""),
                ("تطبيقات على المتغيرات", "تخزين اسم المستخدم وعمره وحساب نتيجة بسيطة.", "VIDEO", 600, VIDEO_URLS[3]),
            ],
            "assessment": ("اختبار: المتغيرات وأنواع البيانات", "QUIZ", 10, 60, 3, [
                ("ما فائدة المتغير في البرنامج؟", "SINGLE_CHOICE", 1, [("تخزين قيمة باسم", True), ("إيقاف الحاسوب", False), ("رسم صورة فقط", False)]),
                ("أي قيمة تمثل بيانات نصية؟", "SINGLE_CHOICE", 1, [("«سارة»", True), ("42", False), ("True", False)]),
                ("أي من الآتي يمكن تخزينه في متغير؟", "MULTIPLE_CHOICE", 2, [("رقم", True), ("نص", True), ("قيمة منطقية", True), ("لوحة المفاتيح", False)]),
                ("القيمة المنطقية لها حالتان فقط: صحيح أو خطأ.", "TRUE_FALSE", 1, [("صحيح", True), ("خطأ", False)]),
            ]),
        },
        {
            "title": "الشروط والحلقات",
            "description": "اتخاذ القرارات وتكرار الأوامر داخل البرامج.",
            "lessons": [
                ("الشروط واتخاذ القرار", "استخدام الشرط لتنفيذ تعليمات مختلفة حسب الحالة.", "VIDEO", 600, VIDEO_URLS[4]),
                ("الحلقات التكرارية", "تكرار مجموعة من التعليمات دون كتابتها عدة مرات.", "VIDEO", 600, VIDEO_URLS[5]),
                ("أمثلة وتمارين تفكير", "التمييز بين الحالات التي تحتاج شرطًا أو حلقة.", "TEXT", 360, """نستخدم الشرط عندما تختلف النتيجة حسب حالة معينة. مثال: إذا كانت درجة الطالب 50 أو أكثر، تظهر رسالة نجاح.

نستخدم الحلقة عندما نحتاج إلى تكرار عمل، مثل طباعة الأرقام من 1 إلى 10 أو عرض أسماء الطلاب في قائمة.

اسأل نفسك قبل كتابة الكود: هل أحتاج إلى اتخاذ قرار، أم إلى تكرار؟"""),
            ],
            "assessment": ("اختبار: الشروط والحلقات", "QUIZ", 12, 60, 3, [
                ("متى نستخدم الشرط في البرنامج؟", "SINGLE_CHOICE", 1, [("عند اتخاذ قرار حسب حالة", True), ("عند إغلاق البرنامج فقط", False), ("عند كتابة تعليق", False)]),
                ("ما الغرض الأساسي من الحلقة التكرارية؟", "SINGLE_CHOICE", 1, [("تكرار التعليمات", True), ("حذف المتغيرات", False), ("تغيير الحاسوب", False)]),
                ("أي من الآتي مثال مناسب لاستخدام حلقة؟", "MULTIPLE_CHOICE", 2, [("طباعة الأرقام من 1 إلى 10", True), ("عرض أسماء الطلاب", True), ("اختيار نجاح أو رسوب", False), ("تشغيل الشاشة", False)]),
                ("يمكن أن يحتوي البرنامج على شرط داخل حلقة تكرارية.", "TRUE_FALSE", 1, [("صحيح", True), ("خطأ", False)]),
            ]),
        },
        {
            "title": "الدوال والمشروع النهائي",
            "description": "تنظيم الكود باستخدام الدوال وتطبيق المفاهيم في مشروع صغير.",
            "lessons": [
                ("مفهوم الدوال", "تنظيم الأوامر المتكررة في أجزاء قابلة لإعادة الاستخدام.", "VIDEO", 540, VIDEO_URLS[6]),
                ("تنظيم الكود", "كتابة كود واضح وتقسيم المهام إلى دوال.", "TEXT", 360, """الدالة هي مجموعة تعليمات لها اسم، ويمكن استدعاؤها كلما احتجنا إليها. بدلًا من كتابة نفس الخطوات أكثر من مرة، نضعها داخل دالة.

تقسيم البرنامج إلى دوال صغيرة يجعل الكود أوضح وأسهل للاختبار. اجعل لكل دالة هدفًا واحدًا واضحًا.

في مشروعك النهائي، اجمع بين المتغيرات والشروط والحلقات والدوال لبناء برنامج صغير."""),
                ("مشروع: آلة حاسبة بسيطة", "تطبيق المفاهيم الأساسية في مشروع صغير.", "VIDEO", 720, VIDEO_URLS[7]),
            ],
            "assessment": ("الاختبار النهائي: أساسيات البرمجة", "EXAM", 20, 70, 2, [
                ("ما الفائدة الرئيسية من الدالة؟", "SINGLE_CHOICE", 1, [("إعادة استخدام مجموعة من التعليمات", True), ("زيادة حجم الشاشة", False), ("حذف قاعدة البيانات", False)]),
                ("أي المفاهيم يمكن أن تظهر في مشروع آلة حاسبة بسيطة؟", "MULTIPLE_CHOICE", 2, [("المتغيرات", True), ("الشروط", True), ("الدوال", True), ("تغيير لوحة المفاتيح", False)]),
                ("تقسيم البرنامج إلى دوال صغيرة يجعل فهمه وصيانته أسهل.", "TRUE_FALSE", 1, [("صحيح", True), ("خطأ", False)]),
                ("ما الخطوة الأفضل قبل البدء في مشروع برمجي؟", "SINGLE_CHOICE", 1, [("تحديد الهدف وخطة الحل", True), ("كتابة أوامر عشوائية", False), ("تغيير اسم الحاسوب", False)]),
                ("الاختبار جزء مهم من بناء البرنامج لأنه يساعد على اكتشاف الأخطاء.", "TRUE_FALSE", 1, [("صحيح", True), ("خطأ", False)]),
            ]),
        },
    ],
}


def teacher():
    teachers = User.objects.filter(role=User.Role.TEACHER).order_by("id")
    selected = teachers.filter(email=os.getenv("SEED_TEACHER_EMAIL")).first() if os.getenv("SEED_TEACHER_EMAIL") else teachers.first()
    if not selected:
        raise RuntimeError("Create a TEACHER user first, or set SEED_TEACHER_EMAIL to an existing teacher.")
    return selected


@transaction.atomic
def seed():
    owner = teacher()
    course, _ = Course.objects.update_or_create(
        slug=COURSE["slug"],
        defaults={"teacher": owner, "title": COURSE["title"], "description": COURSE["description"], "category": Course.Category.FOUNDATION, "visibility": Course.Visibility.PUBLIC},
    )
    total_lessons = total_questions = 0
    for section_order, section_data in enumerate(COURSE["sections"], 1):
        section, _ = CourseSection.objects.update_or_create(
            course=course, order=section_order,
            defaults={"title": section_data["title"], "description": section_data["description"]},
        )
        last_lesson = None
        for lesson_order, (title, description, lesson_type, duration, body) in enumerate(section_data["lessons"], 1):
            lesson, _ = Lesson.objects.update_or_create(
                section=section, order=lesson_order,
                defaults={"title": title, "description": description, "type": lesson_type, "duration_seconds": duration},
            )
            content, _ = LessonContent.objects.get_or_create(lesson=lesson)
            content.video_url = body if lesson_type == Lesson.LessonType.VIDEO else ""
            content.text = body if lesson_type == Lesson.LessonType.TEXT else ""
            content.save(update_fields=["video_url", "text"])
            last_lesson = lesson
            total_lessons += 1

        title, assessment_type, time_limit, passing_score, max_attempts, questions = section_data["assessment"]
        assessment, _ = Assessment.objects.update_or_create(
            course=course, lesson=last_lesson, title=title,
            defaults={"description": "تقييم لقياس فهم دروس هذا القسم.", "type": assessment_type, "time_limit_minutes": time_limit, "passing_score": passing_score, "max_attempts": max_attempts, "is_published": True, "shuffle_questions": False, "shuffle_choices": False},
        )
        for order, (text, question_type, points, choices) in enumerate(questions, 1):
            question, _ = Question.objects.update_or_create(
                assessment=assessment, order=order,
                defaults={"text": text, "type": question_type, "points": points, "explanation": "راجع الدرس المرتبط بهذا السؤال."},
            )
            Choice.objects.filter(question=question).delete()
            Choice.objects.bulk_create([Choice(question=question, text=choice_text, is_correct=correct, order=choice_order) for choice_order, (choice_text, correct) in enumerate(choices, 1)])
            total_questions += 1

    print(f"Seeded: {course.title}")
    print(f"Teacher: {owner.email} | Sections: {len(COURSE['sections'])} | Lessons: {total_lessons} | Quizzes: {len(COURSE['sections'])} | Questions: {total_questions}")
    print("Add YouTube embed URLs to VIDEO_URLS, then run this file again.")


if __name__ == "__main__":
    seed()
