
A simple, from-scratch recreation of how an AI predicts text using probability.

##  How It Works
1. **Reads the Dataset:** Loads a local text file (`read.txt`) and tokenizes it into individual words.
2. **Builds the Brain:** Creates a dictionary where the **key** is your input word, and the **value** is a list containing every word that appears immediately after it in the text.
3. **Calculates Probabilities:** Uses Python's `collections` module (`Counter`) to tally and compare how often each next word occurs.
4. **Generates Output:** Picks a probable next word using weighted sampling (`random.choices`) and displays it right next to your input word—similar to how real language models predict text!

##  How to Run
1. Make sure `main.py` and `read.txt` are in the same folder.
2. Run the script:
   ```bash
   python main.py
   ```
3. Enter any word when prompted to see its predicted next word!
