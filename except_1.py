import pandas as pd

class EXC:
    def __init__(self, File1, File2): 
        self.File1 = File1     
        self.File2 = File2  

    def Proverka(self):
        try:
            data_File1 = pd.read_csv(self.File1)
            data_File2 = pd.read_csv(self.File2)
        except FileNotFoundError as err:
            print(f"Ошибка: Файл не найден — {err}")
            return
        
        except pd.errors.EmptyDataError:
            print(f"Возникла следующая ошибка: Датафрейм пуст.")
            return


        if list(data_File1.columns) == list(data_File2.columns):
            print("Чтение датафрейма завершено успешно Структура совпадает")
        else:
            print("Структура датафрейма НЕ соответствует ожидаемой.")
            print(f"- Ожидаемые столбцы: {list(data_File2.columns)}")
            print(f"- Фактические столбцы: {list(data_File1.columns)}")

            

            matched_cols = data_File2.columns.intersection(data_File1.columns)
            for name in matched_cols:
                if data_File1[name].dtype != data_File2[name].dtype:
                    print(f"- В столбце '{name}' тип данных не соответствует ожидаемому")
                    print(f"  Ожидался: {data_File2[name].dtype}, Фактически: {data_File1[name].dtype}")

def run_check():
    inspect = EXC(File1="var1.csv", File2="var11.csv")
    inspect.Proverka()

if __name__ == "__main__":
    run_check()
