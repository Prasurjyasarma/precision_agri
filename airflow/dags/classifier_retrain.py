from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2026, 6, 28),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

def validate_images():
    print("Validating newly collected crop and weed images...")

def augment_data():
    print("Augmenting training dataset...")

def fine_tune_resnet():
    print("Fine-tuning ResNet50 classifier model...")

with DAG(
    'classifier_retrain',
    default_args=default_args,
    description='Validate, augment, and retrain ResNet50 weed classifier',
    schedule_interval=None,
    catchup=False,
) as dag:

    t1 = PythonOperator(
        task_id='validate_images',
        python_callable=validate_images,
    )

    t2 = PythonOperator(
        task_id='augment_data',
        python_callable=augment_data,
    )

    t3 = PythonOperator(
        task_id='fine_tune_resnet',
        python_callable=fine_tune_resnet,
    )

    t1 >> t2 >> t3
