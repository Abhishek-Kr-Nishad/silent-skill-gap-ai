from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.db.models import Avg, Count

from .models import QuizQuestion, Skill, QuizAttempt, SkillGapResult
from .serializers import QuizQuestionSerializer


# -------------------------
# Home
# -------------------------
def home(request):
    return JsonResponse({"message": "Silent Skill Gap AI Backend Running"})


# -------------------------
# Fetch Quiz Questions
# -------------------------
@api_view(['GET'])
def get_quiz_questions(request, skill_name):
    try:
        skill = Skill.objects.get(name=skill_name)
        questions = QuizQuestion.objects.filter(skill=skill)
        serializer = QuizQuestionSerializer(questions, many=True)
        return Response(serializer.data)
    except Skill.DoesNotExist:
        return Response({"error": "Skill not found"}, status=404)


# -------------------------
# Submit Quiz
# -------------------------
@api_view(['POST'])
def submit_quiz(request):
    user_id = request.data.get("user_id")
    skill_name = request.data.get("skill")
    answers = request.data.get("answers")
    avg_time = request.data.get("avg_time_per_question")
    retry_count = request.data.get("retry_count")

    try:
        user = User.objects.get(id=user_id)
        skill = Skill.objects.get(name=skill_name)
    except:
        return Response({"error": "Invalid user or skill"}, status=400)

    questions = QuizQuestion.objects.filter(skill=skill)

    total_questions = questions.count()
    correct_count = 0

    for question in questions:
        q_id = str(question.id)
        if q_id in answers:
            if answers[q_id] == question.correct_option:
                correct_count += 1

    score = (correct_count / total_questions) * 100 if total_questions > 0 else 0

    QuizAttempt.objects.create(
        user=user,
        skill=skill,
        score=score,
        avg_time_per_question=avg_time,
        retry_count=retry_count
    )

    return Response({
        "score": score,
        "correct_answers": correct_count,
        "total_questions": total_questions
    })


# -------------------------
# Analyze Skill Gap
# -------------------------
@api_view(['GET'])
def analyze_skill_gap(request, user_id, skill_name):
    try:
        user = User.objects.get(id=user_id)
        skill = Skill.objects.get(name=skill_name)
    except:
        return Response({"error": "Invalid user or skill"}, status=400)

    latest_attempt = QuizAttempt.objects.filter(
        user=user,
        skill=skill
    ).order_by('-created_at').first()

    if not latest_attempt:
        return Response({"error": "No attempts found"}, status=404)

    score = latest_attempt.score
    time = latest_attempt.avg_time_per_question
    retries = latest_attempt.retry_count

    gap_probability = 0

    if score < 50:
        gap_probability += 50
    if time > 15:
        gap_probability += 25
    if retries > 2:
        gap_probability += 25

    explanation = "Low performance detected." if gap_probability >= 50 else "Skill looks stable."

    SkillGapResult.objects.create(
        user=user,
        skill=skill,
        gap_probability=gap_probability,
        explanation=explanation
    )

    return Response({
        "gap_probability": gap_probability,
        "explanation": explanation
    })


# -------------------------
# Dashboard Analytics
# -------------------------
@api_view(['GET'])
def user_dashboard(request, user_id):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    skills = Skill.objects.all()
    dashboard_data = []

    for skill in skills:
        attempts = QuizAttempt.objects.filter(user=user, skill=skill)

        if attempts.exists():
            avg_score = attempts.aggregate(Avg('score'))['score__avg']
            avg_time = attempts.aggregate(Avg('avg_time_per_question'))['avg_time_per_question__avg']
            total_attempts = attempts.aggregate(Count('id'))['id__count']

            latest_gap = SkillGapResult.objects.filter(
                user=user,
                skill=skill
            ).order_by('-created_at').first()

            gap_probability = latest_gap.gap_probability if latest_gap else 0

            dashboard_data.append({
                "skill": skill.name,
                "average_score": round(avg_score, 2),
                "average_time": round(avg_time, 2),
                "total_attempts": total_attempts,
                "latest_gap_probability": gap_probability
            })

    return Response({
        "user": user.username,
        "skills": dashboard_data
    })