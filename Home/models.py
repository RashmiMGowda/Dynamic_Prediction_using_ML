from django.db import models

class DatasetRepository(models.Model):
    userID=models.IntegerField()
    datasetName=models.CharField(max_length=30)
    datasetType=models.CharField(max_length=20)
    dataset=models.FileField(upload_to='database_files')

    def __str__(self):
        return self.datasetName

class ResultRepository(models.Model):
    user_id=models.IntegerField()
    dataid=models.IntegerField()
    selected_features=models.TextField()
    selected_target=models.CharField(max_length=70)
    algorithm_name=models.CharField(max_length=100)
    model_path=models.CharField(max_length=100)
    accuracy=models.CharField(max_length=30)
    lable_encoder_dict=models.TextField(null=True)
    fileName=models.CharField(max_length=100)
    date = models.DateTimeField(auto_now_add=True)

class UserRegistration(models.Model):
    username=models.CharField(max_length=70)
    mobile=models.IntegerField()
    email=models.EmailField()
    password=models.CharField(max_length=50)

