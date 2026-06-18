# Global Country Database

A command-line interface (CLI) application built in Python that allows users to search for countries by their starting letter and view comprehensive profile details.

---

## Prerequisites

Before running the application, ensure you have:
* **Python 3.x** installed on your system.
* The CSV file named `country.csv` located in the **same directory** as the script.

### CSV File Requirements
(If you decide to make your own CSV file)
The `country.csv` file must contain a header row with the following exact column names:
`Country`, `Capital`, `Main Language`, `Population`, `Continent`, `GDP`, `GDP per Capita`, `Average Life Expectancy`

---

## How to Use

1. **Download the Script:** Place the Python script and the `country.csv` file into the same folder.
2. **Run the Program:** Open your terminal or command prompt, navigate to the folder, and run:
   ```Python
   python project.py
   ```

4. **Navigate the Menu:**
   * Enter `1` to search for a country.
   * Enter `2` to exit the program.

5. **Search and View:**
   * After selecting the search option, input a single letter (e.g., `C`).
   * Choose the corresponding number of the country you want to view from the generated list.
   * The program will display the country's full profile, including its capital, population, continent, and economic data.
