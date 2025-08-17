# Tic-Tac-Toe AI with a Colorful Terminal Interface

Welcome to Tic-Tac-Toe AI! This isn't just your standard Tic-Tac-Toe game. It features an intelligent AI opponent that learns from data, all wrapped in a vibrant and colorful terminal interface. The AI is powered by a Decision Tree model trained on a dataset generated from thousands of simulated games.

## ✨ Features

* **Intelligent AI Opponent**: Play against a challenging AI trained with a `scikit-learn` Decision Tree classifier.
* **Colorful Terminal UI**: A visually appealing and user-friendly command-line interface.
* **Complete ML Workflow**: The repository includes the entire pipeline from data generation to model training and final game integration.
* **Well-Documented Code**: Clear and commented code, including a Jupyter Notebook that walks through the model creation process.

## 🤖 How It Works

The AI opponent was built following these steps:

1.  **Data Generation**: The `tic_tac_toe_base.py` script was run in a loop, simulating thousands of games between two random players. The state of the board and the outcome of each game were saved to `tic_tac_toe_dataset.csv`.
2.  **Model Training**: The `experiments.ipynb` notebook loads the dataset, cleans it, and then trains a Decision Tree classifier to predict the best move given a board state. The trained model is then saved to a file (`DTmodel.model`).
3.  **Game Integration**: The final `tic_tac_toe_ml.py` game loads the pre-trained `DTmodel.model` file. When it's the AI's turn to move, it uses the model to predict the most strategic move and plays against you.

## 🚀 Getting Started

Follow these instructions to get the game running on your local machine.

### Prerequisites

* Python 3.8 or higher
* pip (Python package installer)
* pandas
* sklearn

