Quiz Game
A Python true/false quiz application that retrieves questions
dynamically from the Open Trivia Database. The
app uses a modular design to separate question data, quiz logic,
question models, and the user interface.
Features
- Fetches 10 True/False questions from Open Trivia Database.
- Retrieves question data dynamically through an HTTP API request.
- Checks for HTTP request errors.
- Parses the API response as JSON.
- Uses separate modules for question objects, quiz logic, and the UI.
Project structure
.
├── main.py
├── question_model.py
├── data.py
├── quiz_brain.py
└── ui.py
Requirements
- Python 3
- requests
- Tkinter (typically included with standard Python installations)
Install the Python dependency:
pip install requests
Run the application
Clone the repository:
git clone [https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git](https://github.com/mardydy58-dev)
cd YOUR_REPOSITORY
Run the application:
python main.py
Data source
Questions are retrieved from the Open Trivia Database API. The request
uses these parameters:
- amount: 10
- type: boolean
The response is parsed as JSON, and the question list is extracted from
the results field.
How it works
1. The data module requests 10 True/False questions from the API.
2. The response is checked for HTTP errors and parsed as JSON.
3. The question entries are passed to the main script.
4. The main script creates Question objects and builds a question
   bank.
5. Quiz_Brain manages quiz progress and scoring.
6. QuizInterface displays the quiz.
7. When no questions remain, the final score is displayed.
