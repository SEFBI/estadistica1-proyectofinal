import tkinter as tk 
from tkinter import ttk
from tkinter import filedialog, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import math

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Proyecto Final Práctico Estadistica 1 - Ingenieria en Sistemas de Informacion y ciencias de la computacion")

        self.root.geometry("700x600")

   
        self.btn_select = tk.Button(root, text="Seleccionar archivo", command=self.seleccionar_archivo)
        self.btn_select.pack(pady=10)


        self.label_file = tk.Label(root, text="Ningún archivo seleccionado")
        self.label_file.pack()


        self.frame_plot = tk.Frame(root)
        self.frame_plot.pack(fill=tk.BOTH, expand=True)

    def seleccionar_archivo(self):
        file_path = filedialog.askopenfilename(
            title="Seleccionar archivo TXT",
            filetypes=(("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*"))
        )

        if file_path:
            self.label_file.config(text=file_path)
            try:
                #pandas
                data = pd.read_csv(file_path, sep="\t", header=None)
                self.mostar_resultados(data)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo leer el archivo:\n{e}")

    def mostar_resultados(self, data):
       
        y=data;
        column1 = np.array(y).ravel()


        
        (rango_maximo, rango_minimo, media, mediana, moda, n, varianza,
            desviacion_estandar, numero_intervalos, amplitud_intervalos,serie,k) = self.calcular_estadisticas(data)
        
        

        for widget in self.frame_plot.winfo_children():
            widget.destroy()
      
        fig, ax = plt.subplots(figsize=(6, 4))
        
        bins = np.linspace(serie.min(), serie.max(), k + 1)
        labels = [f"{bins[i]:.2f}-{bins[i+1]:.2f}" for i in range(k)]

       
        serie_agrupada = pd.cut(serie, bins=bins, labels=labels, include_lowest=True)
        tabla_frec = serie_agrupada.value_counts().sort_index()

       
        ax.bar(tabla_frec.index.astype(str), tabla_frec.values, edgecolor='black', alpha=0.7)
        ax.set_xlabel("Rangos de valores")
        ax.set_ylabel("Frecuencia")
        fig.suptitle(f"Histograma de Rangos Sturges: {k} intervalos", fontsize=14)
        ax.set_title(f"Edwin Baquiax  1490-24-2366 -- Andre Salvador", fontsize=10)
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        ax.set_xlabel("Valores")
        ax.set_ylabel("Frecuencia")
       # ax.set_title("Histograma de Rangos")
      
        ax.set_xlabel("Frecuencias")
        ax.set_ylabel("valores")

       
        self.pintar_textos(f"Media: {media}")
        self.pintar_textos(f"Mediana: {mediana}")
        self.pintar_textos(f"Moda: {moda}")
        self.pintar_textos(f"Rango maximo: {rango_maximo} y rango minimo: {rango_minimo}")
        self.pintar_textos(f"N: {n}")
        self.pintar_textos(f"Varianza: {varianza}")
        self.pintar_textos(f"Desviacion Estandar: {desviacion_estandar}")
        self.pintar_textos(f"Calculo de rangos por metodo Sturges: intervalos {numero_intervalos} amplitud {amplitud_intervalos}")
        
        
        canvas = FigureCanvasTkAgg(fig, master=self.frame_plot)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def pintar_textos(self,text):
        self.label_text = tk.Label(self.frame_plot,text=text);
        self.label_text.pack(pady=2)
        
    def calcular_estadisticas(self,data):
     
        serie = pd.Series(np.array(data).ravel())

       
        rango_maximo = serie.max()
        rango_minimo = serie.min()
        media = serie.mean()
        mediana = serie.median()
        moda = ", ".join(serie.mode().sort_values(ascending=False).astype(str).tolist())
        n = serie.count()
        varianza = serie.var()
        desviacion_estandar = serie.std()

        #Sturges
        k = 1 + 3.322 * math.log10(n)
        k = int(round(k))
        numero_intervalos = k

     
        rango = rango_maximo - rango_minimo
        amplitud_intervalos = rango / numero_intervalos

   
        return (rango_maximo, rango_minimo, media, mediana, moda, n, varianza,
                desviacion_estandar, numero_intervalos, amplitud_intervalos,serie,k)
        
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()