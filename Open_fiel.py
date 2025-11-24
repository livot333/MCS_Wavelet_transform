import numpy as np 
import os
import pandas as pd 

class Open_file:
    def __init__(self, file_path, column_pass, row_pass):
        self.file_path = file_path
        self.cols_to_skip = column_pass
        self.rows_to_skip = row_pass

    def open_and_trim(self):
        _, file_extension = os.path.splitext(self.file_path)
        file_extension = file_extension.lower()

        try:
            # --- NAČTENÍ DAT ---
            if file_extension == '.txt' or file_extension == '.csv':
                df = pd.read_csv(self.file_path, delim_whitespace=True, header=None, skiprows=2)
                df = df.replace({99.0: np.nan, 999.0: np.nan})
                df = df.interpolate(method='linear')

            else:
                raise ValueError(f"Neznámý formát souboru: {file_extension}")

            # --- ÚPRAVA PRO ŘÁDKY ---
            if isinstance(self.rows_to_skip, list):
                df = df.drop(self.rows_to_skip, axis=0, errors='ignore')
            elif isinstance(self.rows_to_skip, int):
                df = df.iloc[self.rows_to_skip:, :]
            
            # --- ÚPRAVA PRO SLOUPCE ---
            if isinstance(self.cols_to_skip, list):
                df = df.drop(df.columns[self.cols_to_skip], axis=1, errors='ignore')
            elif isinstance(self.cols_to_skip, int):
                df = df.iloc[:, self.cols_to_skip:]
            
            df = df.reset_index(drop=True)  # aby indexy byly po odstranění řádků konzistentní
            print(f"Soubor {file_extension} úspěšně načten a osekán.")
            return df

        except FileNotFoundError:
            print(f"Chyba: Soubor '{self.file_path}' nebyl nalezen.")
            return None
        except Exception as e:
            print(f"Nastala chyba při načítání: {e}")
            return None
