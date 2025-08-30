import tkinter as tk
from tkinter import ttk, messagebox

def calcular_imc():
    try:
        peso = float(peso_entry.get())
        altura = float(altura_entry.get())
        imc = peso / (altura ** 2)
        imc_result.set(f"{imc:.1f}")
        if imc < 18.5:
            imc_interp.set("Magreza")
        elif imc < 25:
            imc_interp.set("Normal")
        elif imc < 30:
            imc_interp.set("Sobrepeso")
        elif imc < 40:
            imc_interp.set("Obesidade")
        else:
            imc_interp.set("Obesidade grave")
    except ValueError:
        messagebox.showerror("Erro", "Preencha peso e altura corretamente.")

def calcular_gasto():
    try:
        peso = float(gasto_peso_entry.get())
        altura = float(gasto_altura_entry.get())
        idade = int(idade_entry.get())
        sexo = sexo_var.get()
        atividade = atividade_var.get()

        if sexo == "Homem":
            tmb = 66 + (13.8 * peso) + (5 * altura) - (6.8 * idade)
        else:
            tmb = 655 + (9.6 * peso) + (1.9 * altura) - (4.7 * idade)

        fatores = {
            "Sedentário": 1.2,
            "Levemente ativo": 1.375,
            "Moderadamente ativo": 1.55,
            "Muito ativo": 1.725,
            "Extremamente ativo": 1.9
        }

        total = tmb * fatores.get(atividade, 1.2)
        basal_result.set(f"{tmb:.1f} kcal")
        total_result.set(f"{total:.1f} kcal")
    except ValueError:
        messagebox.showerror("Erro", "Preencha todos os campos corretamente.")

def calcular_recomendacoes():
    try:
        calorias = float(calorias_entry.get())
        carbo = calorias * 0.5 / 4
        proteina = calorias * 0.25 / 4
        gordura = calorias * 0.25 / 9

        carbo_result.set(f"{carbo:.1f} g")
        proteina_result.set(f"{proteina:.1f} g")
        gordura_result.set(f"{gordura:.1f} g")
    except ValueError:
        messagebox.showerror("Erro", "Informe um valor válido de calorias.")

# Janela principal
root = tk.Tk()
root.title("NutriSoft")
root.geometry("400x500")

notebook = ttk.Notebook(root)
notebook.pack(fill='both', expand=True)

# Aba IMC
aba_imc = ttk.Frame(notebook)
notebook.add(aba_imc, text="IMC")

ttk.Label(aba_imc, text="Peso (kg):").grid(row=0, column=0, padx=10, pady=5)
peso_entry = ttk.Entry(aba_imc)
peso_entry.grid(row=0, column=1)

ttk.Label(aba_imc, text="Altura (m):").grid(row=1, column=0, padx=10, pady=5)
altura_entry = ttk.Entry(aba_imc)
altura_entry.grid(row=1, column=1)

ttk.Button(aba_imc, text="Calcular IMC", command=calcular_imc).grid(row=2, column=0, columnspan=2, pady=10)
imc_result = tk.StringVar()
ttk.Label(aba_imc, text="Resultado:").grid(row=3, column=0)
ttk.Label(aba_imc, textvariable=imc_result).grid(row=3, column=1)
imc_interp = tk.StringVar()
ttk.Label(aba_imc, text="Interpretação:").grid(row=4, column=0)
ttk.Label(aba_imc, textvariable=imc_interp).grid(row=4, column=1)

# Aba Gasto Calórico
aba_gasto = ttk.Frame(notebook)
notebook.add(aba_gasto, text="Gasto Calórico")

ttk.Label(aba_gasto, text="Sexo:").grid(row=0, column=0, padx=10, pady=5)
sexo_var = tk.StringVar(value="Homem")
ttk.Combobox(aba_gasto, textvariable=sexo_var, values=["Homem", "Mulher"], state="readonly").grid(row=0, column=1)

ttk.Label(aba_gasto, text="Peso (kg):").grid(row=1, column=0)
gasto_peso_entry = ttk.Entry(aba_gasto)
gasto_peso_entry.grid(row=1, column=1)

ttk.Label(aba_gasto, text="Altura (cm):").grid(row=2, column=0)
gasto_altura_entry = ttk.Entry(aba_gasto)
gasto_altura_entry.grid(row=2, column=1)

ttk.Label(aba_gasto, text="Idade:").grid(row=3, column=0)
idade_entry = ttk.Entry(aba_gasto)
idade_entry.grid(row=3, column=1)

ttk.Label(aba_gasto, text="Atividade:").grid(row=4, column=0)
atividade_var = tk.StringVar(value="Sedentário")
ttk.Combobox(aba_gasto, textvariable=atividade_var, values=[
    "Sedentário", "Levemente ativo", "Moderadamente ativo", "Muito ativo", "Extremamente ativo"
], state="readonly").grid(row=4, column=1)

ttk.Button(aba_gasto, text="Calcular Gasto", command=calcular_gasto).grid(row=5, column=0, columnspan=2, pady=10)
basal_result = tk.StringVar()
ttk.Label(aba_gasto, text="Gasto Basal:").grid(row=6, column=0)
ttk.Label(aba_gasto, textvariable=basal_result).grid(row=6, column=1)
total_result = tk.StringVar()
ttk.Label(aba_gasto, text="Gasto Total:").grid(row=7, column=0)
ttk.Label(aba_gasto, textvariable=total_result).grid(row=7, column=1)

# Aba Recomendações
aba_recom = ttk.Frame(notebook)
notebook.add(aba_recom, text="Recomendações")

ttk.Label(aba_recom, text="Calorias diárias (kcal):").grid(row=0, column=0, padx=10, pady=5)
calorias_entry = ttk.Entry(aba_recom)
calorias_entry.grid(row=0, column=1)

ttk.Button(aba_recom, text="Calcular", command=calcular_recomendacoes).grid(row=1, column=0, columnspan=2, pady=10)
carbo_result = tk.StringVar()
ttk.Label(aba_recom, text="Carboidratos (50%):").grid(row=2, column=0)
ttk.Label(aba_recom, textvariable=carbo_result).grid(row=2, column=1)
proteina_result = tk.StringVar()
ttk.Label(aba_recom, text="Proteína (25%):").grid(row=3, column=0)
ttk.Label(aba_recom, textvariable=proteina_result).grid(row=3, column=1)
gordura_result = tk.StringVar()
ttk.Label(aba_recom, text="Gordura (25%):").grid(row=4, column=0)
ttk.Label(aba_recom, textvariable=gordura_result).grid(row=4, column=1)

root.mainloop()
