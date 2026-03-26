🌍 Prediction and Analysis of Air Quality Index using Machine Learning



📌 Project Overview

This project predicts **Air Quality Index (AQI)** using Machine Learning algorithms based on pollutant data such as PM2.5, PM10, NO2, SO2, CO, and O3.

It is developed using **Django + Machine Learning**, providing both prediction and analysis of air pollution.

📂 Project Structure

```
PREDICTION_OF_AIR_POLLUTION/
│
├── .idea/                      # IDE configuration files
├── Database/
│   └── prediction_of_air_pollution.sql   # Database file
│
├── prediction_of_air_pollution/
│   ├── datasets/              # Dataset folder
│   ├── prediction_of_air_pollution/  # Main Django project
│   ├── Remote_User/           # User module
│   ├── Service_Provider/      # Admin/Service module
│   ├── Template/              # HTML templates
│   ├── Air_Pollution_Datasets.csv
│   ├── labeled_data.csv
│   └── manage.py              # Django entry point
│
├── venv/                      # Virtual environment (ignored)
├── Datastructure.txt
```



⚙️ Installation & Setup

1️⃣ Clone Repository

```bash
git clone https://github.com/Indhu-18-10/Prediction_of_AQI_using_ML_algorithms.git
cd Prediction_of_AQI_using_ML_algorithms
```



2️⃣ Create Virtual Environment

```bash
python -m venv venv
```



3️⃣ Activate Environment

```bash
venv\Scripts\activate
```



4️⃣ Install Requirements

```bash
pip install django pandas numpy scikit-learn matplotlib
```



5️⃣ Run Server

```bash
python manage.py runserver
```


6️⃣ Open in Browser
http://127.0.0.1:8000/


🧠 Machine Learning Models Used

* Decision Tree
* Random Forest ⭐
* Support Vector Machine (SVM)
* Linear Regression



🔄 Workflow

1. Upload dataset
2. Preprocess data
3. Train models
4. Evaluate performance
5. Predict AQI



📊 Features

* AQI prediction system
* Multiple ML model comparison
* Data visualization
* User login system
* Interactive interface



📈 Evaluation Metrics

* Accuracy
* Precision
* Recall
* F1-Score
* Confusion Matrix

---

🛠️ Technologies Used

* Python
* Django
* Scikit-learn
* Pandas
* NumPy
* SQLite

🔮 Future Enhancements

* Real-time AQI prediction
* IoT sensor integration
* Mobile app development
* Deep learning models

⭐ Conclusion

This project demonstrates how Machine Learning can be used effectively for predicting air quality and helping in environmental monitoring.

