import numpy as np 
import os
import pandas as pd 

class Open_file:
    def __init__(self,file_path, column_pass,row_pass):
        self.file_path = file_path
        self.cols_to_skip = column_pass
        self.rows_to_skip = row_pass

    def open_and_trim(self):
        _, file_extension = os.path.splitext(self.file_path)
        file_extension = file_extension.lower()

        df = None # df = DataFrame (tabulka dat)

        try:
            if isinstance(self.rows_to_skip, list):
            # Pokud je to seznam [1, 3, 5], vyhodíme konkrétní řádky
            # axis=0 znamená řádky
            # errors='ignore' zajistí, že to nespadne, když řádek neexistuje
                 df = df.drop(self.rows_to_skip, axis=0, errors='ignore')
            else:
            # Pokud je to číslo, ořízneme vršek (tvůj původní nápad)
                df = df.iloc[self.rows_to_skip:, :]

        # --- ÚPRAVA PRO SLOUPCE (COLUMNS) ---
            if isinstance(self.cols_to_skip, list):
            # Pokud je to seznam indexů sloupců [0, 2], vyhodíme je
                df = df.drop(df.columns[self.cols_to_skip], axis=1, errors='ignore')
            else:
            # Pokud je to číslo, ořízneme zleva
                df = df.iloc[:, self.cols_to_skip:]
            
                print(f"Soubor {file_extension} úspěšně načten a osekán.")
            return df

        except FileNotFoundError:
            print(f"Chyba: Soubor '{self.file_path}' nebyl nalezen.")
            return None
        except Exception as e:
            print(f"Nastala chyba při načítání: {e}")
            return None