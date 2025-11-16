from django.db import models
from datetime import datetime, timedelta

class Lesson(models.Model):
    lesson = models.CharField(max_length=100)              
    time = models.TimeField()      
    end = models.TimeField()       

    @property
    def duration(self):
        fmt = "%H:%M:%S"

        start = datetime.strptime(str(self.time), fmt)
        end = datetime.strptime(str(self.end), fmt)
        # Agar end < start bo'lsa (kechani bosib o'tsa)
        if end < start:
            end += timedelta(days=1)

        diff = end - start
        total_minutes = diff.total_seconds() // 60

        hours = int(total_minutes // 60)
        minutes = int(total_minutes % 60)

        if hours > 0:
            return f"{hours} час {minutes} минут"
        else:
            return f"{minutes} минута"

    def __str__(self):
        return self.lesson

