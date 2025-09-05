# DASS-21 Web App

This project is a web application that utilizes machine learning models to predict stress, depression, and anxiety based on user input. The application is built using Flask for the backend and Tailwind CSS for the frontend.

## Project Structure

```
dass-21-web-app
├── static
│   ├── css
│   │   └── style.css       # Custom styles for the application
│   └── js
│       └── main.js         # JavaScript for handling API requests
├── templates
│   └── index.html          # Main HTML template for the application
├── app.py                  # Backend application serving API endpoints
├── requirements.txt        # Python dependencies for the project
└── README.md               # Documentation for the project
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd dass-21-web-app
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required dependencies:**
   ```
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```
   python app.py
   ```

5. **Access the application:**
   Open your web browser and go to `http://127.0.0.1:5000`.

## Usage

- The application provides three endpoints for predictions:
  - **Stress Prediction:** Send a POST request to `/predict/stress` with the required parameters.
  - **Depression Prediction:** Send a POST request to `/predict/depression` with the required parameters.
  - **Anxiety Prediction:** Send a POST request to `/predict/anxiety` with the required parameters.

- The frontend allows users to input their responses to the DASS-21 questionnaire and receive predictions based on their inputs.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.