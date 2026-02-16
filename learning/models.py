from django.db import models
from django.contrib.auth.models import User


# 1️⃣ Skill Model
class Skill(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# 2️⃣ Quiz Question Model
class QuizQuestion(models.Model):
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    question_text = models.TextField()
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)
    correct_option = models.CharField(max_length=1)

    def __str__(self):
        return self.question_text


# 3️⃣ Coding Question Model
class CodingQuestion(models.Model):
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    sample_input = models.TextField()
    sample_output = models.TextField()

    def __str__(self):
        return self.title


# 4️⃣ Quiz Attempt Model
class QuizAttempt(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    score = models.FloatField()
    avg_time_per_question = models.FloatField()
    retry_count = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.skill.name} Quiz"


# 5️⃣ Coding Attempt Model
class CodingAttempt(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    passed_testcases = models.IntegerField()
    total_testcases = models.IntegerField()
    submission_count = models.IntegerField()
    avg_execution_time = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.skill.name} Coding"


# 6️⃣ Skill Gap Prediction Result
class SkillGapResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    gap_probability = models.FloatField()
    explanation = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.skill.name} Gap"
