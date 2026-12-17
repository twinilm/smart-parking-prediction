\# 🚗 Smart Parking Prediction System



A machine learning-based web application that predicts parking occupancy and available parking slots using historical parking data and Random Forest Regression.



\## Features



\- Parking occupancy prediction

\- Available parking slot estimation

\- Capacity, hour and day-based predictions

\- Color-coded parking availability status

\- Interactive 3D glassmorphism user interface

\- Flask REST API integration

\- Input validation and error handling



\## Technology Stack



| Component | Technology |

|---|---|

| Programming Language | Python |

| Machine Learning | Random Forest Regressor |

| Backend | Flask |

| Frontend | HTML, CSS, JavaScript |

| Data Processing | Pandas, NumPy |

| ML Library | Scikit-learn |

| Model Serialization | Joblib |



\## Model Performance



\- Algorithm: Random Forest Regression

\- Number of estimators: 100

\- Training data: 80%

\- Testing data: 20%

\- Random state: 42

\- R² Score: 0.9473



The model explains approximately 94.73% of occupancy variance on the held-out historical test set. Performance on future or unseen parking locations may differ.



\## System Architecture



```text

Historical Parking Dataset

&#x20;          |

&#x20;          v

Data Preprocessing

&#x20;          |

&#x20;          v

Random Forest Regression

&#x20;          |

&#x20;          v

Trained ML Model

&#x20;          |

&#x20;          v

Flask REST API

&#x20;          |

&#x20;          v

Interactive Web Interface

```



\## Project Structure



```text

smart-parking-prediction/

├── templates/

│   └── index.html

├── app.py

├── predict.py

├── train\_model.py

├── parking\_model.pkl

├── requirements.txt

├── .gitignore

└── README.md

```



\## Installation and Setup



Clone the repository:



```bash

git clone https://github.com/twinilm/smart-parking-prediction.git

cd smart-parking-prediction

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Run the application:



```bash

python app.py

```



Open the application in your browser:



```text

http://127.0.0.1:5000

```



\## API Endpoint



```http

GET /predict?capacity=500\&hour=10\&day=3

```



The API returns predicted occupancy, available slots and parking status.



\## Dataset



The model uses historical parking records containing parking capacity, occupancy and timestamps.



The original dataset is excluded from the repository pending verification of redistribution permissions. Retraining requires obtaining the original dataset and saving it as `parking.csv`.



\## Future Enhancements



\- Live parking sensor integration

\- Location-based parking recommendations

\- Historical occupancy visualization

\- Time-based model evaluation

\- Cloud deployment

\- Mobile-friendly interface



\## Author



\*\*Mudadla Twinil Kumar\*\*



GitHub: https://github.com/twinilm



\## Project Purpose



Developed as an academic and portfolio project demonstrating machine learning, backend development, REST API integration and interactive web application development.

