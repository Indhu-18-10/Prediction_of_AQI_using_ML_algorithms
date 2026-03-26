from django.db.models import Avg, Q
from django.shortcuts import render, redirect
from django.http import HttpResponse
import os
import pandas as pd
import xlwt

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn import svm
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split

from django.conf import settings
from Remote_User.models import ClientRegister_Model, air_quality_type, air_quality_type_ratio, detection_accuracy


def serviceproviderlogin(request):
    if request.method == "POST":
        admin = request.POST.get('username')
        password = request.POST.get('password')
        if admin == "Admin" and password == "Admin":
            return redirect('View_Remote_Users')
    return render(request, 'SProvider/serviceproviderlogin.html')


def Find_Air_Pollution_Predicted_Ratio(request):
    air_quality_type_ratio.objects.all().delete()
    categories = ['Poor', 'Very Poor', 'Severe', 'Moderate', 'Satisfactory']
    total_count = air_quality_type.objects.count()

    for kword in categories:
        count = air_quality_type.objects.filter(Prediction=kword).count()
        ratio = (count / total_count) * 100 if total_count > 0 else 0
        if ratio != 0:
            air_quality_type_ratio.objects.create(names=kword, ratio=ratio)

    obj = air_quality_type_ratio.objects.all()
    return render(request, 'SProvider/Find_Air_Pollution_Predicted_Ratio.html', {'objs': obj})


def View_Air_Pollution_Predicted_Details(request):
    obj = air_quality_type.objects.all().order_by('-Date')  # Sorted latest first
    return render(request, 'SProvider/View_Air_Pollution_Predicted_Details.html', {'objs': obj})


def View_Remote_Users(request):
    obj = ClientRegister_Model.objects.all()
    return render(request, 'SProvider/View_Remote_Users.html', {'objects': obj})


def charts(request, chart_type):
    chart1 = detection_accuracy.objects.values('names').annotate(dcount=Avg('ratio'))
    return render(request, "SProvider/charts.html", {'form': chart1, 'chart_type': chart_type})


def likeschart(request, like_chart):
    charts = air_quality_type_ratio.objects.values('names').annotate(dcount=Avg('ratio'))
    return render(request, "SProvider/likeschart.html", {'form': charts, 'like_chart': like_chart})


def charts1(request, chart_type):
    chart1 = detection_accuracy.objects.values('names').annotate(dcount=Avg('ratio'))
    return render(request, "SProvider/charts.html", {'form': chart1, 'chart_type': chart_type})


def Train_Test_Datasets(request):
    detection_accuracy.objects.all().delete()

    # Load dataset
    df = pd.read_csv('Air_Pollution_Datasets.csv', encoding='latin-1')

    # Map AQI bucket to numeric
    def apply_results(results):
        mapping = {
            'Poor': 0,
            'Very Poor': 1,
            'Severe': 2,
            'Moderate': 3,
            'Satisfactory': 4,
            'Good': 5
        }
        return mapping.get(results, -1)

    df['results'] = df['AQI_Bucket'].apply(apply_results)

    X = df['MID']
    y = df['results']

    # Save labeled CSV safely
    folder_path = os.path.join(settings.BASE_DIR, 'datasets')
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    file_path = os.path.join(folder_path, 'labeled_data.csv')
    df.to_csv(file_path, index=False)

    # Convert text to vector
    cv = CountVectorizer()
    x = cv.fit_transform(X)

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.20)

    # Train and evaluate models
    models_info = [
        ('SVM', svm.LinearSVC()),
        ('Logistic Regression', LogisticRegression(random_state=0, solver='lbfgs', max_iter=1000)),
        ('Decision Tree Classifier', DecisionTreeClassifier()),
        ('KNeighborsClassifier', KNeighborsClassifier())
    ]

    for name, model in models_info:
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred) * 100
        print(f"{name} Accuracy: {acc}")
        print("Classification Report:\n", classification_report(y_test, y_pred))
        print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
        detection_accuracy.objects.create(names=name, ratio=acc)

    # Return all model accuracies sorted descending
    obj = detection_accuracy.objects.all().order_by('-ratio')
    return render(request, 'SProvider/Train_Test_Datasets.html', {'objs': obj})


def Download_Trained_DataSets(request):
    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename="PredictedData.xls"'

    wb = xlwt.Workbook(encoding='utf-8')
    ws = wb.add_sheet("sheet1")

    # Sheet header
    font_style = xlwt.XFStyle()
    font_style.font.bold = True

    obj = air_quality_type.objects.all()

    # Write data
    for row_num, my_row in enumerate(obj, start=1):
        ws.write(row_num, 0, my_row.aid, font_style)
        ws.write(row_num, 1, my_row.City, font_style)
        ws.write(row_num, 2, my_row.Date, font_style)
        ws.write(row_num, 3, my_row.PM2andhalf, font_style)
        ws.write(row_num, 4, my_row.PM10, font_style)
        ws.write(row_num, 5, my_row.NO, font_style)
        ws.write(row_num, 6, my_row.NO2, font_style)
        ws.write(row_num, 7, my_row.Nox, font_style)
        ws.write(row_num, 8, my_row.NH3, font_style)
        ws.write(row_num, 9, my_row.CO, font_style)
        ws.write(row_num, 10, my_row.SO2, font_style)
        ws.write(row_num, 11, my_row.O3, font_style)
        ws.write(row_num, 12, my_row.Benzene, font_style)
        ws.write(row_num, 13, my_row.Toluene, font_style)
        ws.write(row_num, 14, my_row.Xylene, font_style)
        ws.write(row_num, 15, my_row.AQI, font_style)
        ws.write(row_num, 16, my_row.Prediction, font_style)

    wb.save(response)
    return response
