## FastAPI

<!-- virtual environment -->

python3 -m venv .venv
source .venv/bin/activate

<!-- install fastapi -->

pip install fastapi

<!-- install uvicorn -->

pip install uvicorn

<!-- create requirements.txt -->

pip freeze > requirements.txt

<!-- run the app -->

<!-- python main.py -->
uvicorn main:app --reload
