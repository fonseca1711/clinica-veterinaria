import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from tkcalendar import Calendar


class Animal:
    def __init__(self, nome, idade):
        self._nome = nome
        self._idade = idade

    def __str__(self):
        return f"{self._nome} ({self._idade} anos)"

class Cachorro(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)

class Gato(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)

class Cliente:
    def __init__(self, nome, telefone):
        self.nome = nome
        self.telefone = telefone
        self.animais = []

    def adicionar_animal(self, animal):
        self.animais.append(animal)

class Consulta:
    def __init__(self, animal, data, motivo):
        self.animal = animal
        self.data = data
        self.motivo = motivo

    def __str__(self):
        return f"{self.data.strftime('%d/%m/%Y %H:%M')} - {self.animal._nome}: {self.motivo}"

class ClinicaVeterinaria:
    def __init__(self, nome):
        self.nome = nome
        self.clientes = []
        self.consultas = []

    def cadastrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def agendar_consulta(self, consulta):
        self.consultas.append(consulta)

    def listar_consultas(self):
        return [str(c) for c in self.consultas]


clinica = ClinicaVeterinaria("Clínica Pet Vida")

root = tk.Tk()
root.title("🐾 Clínica Veterinária Pet Vida")
root.geometry("600x500")
root.configure(bg="#f0f4f7")

style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background="#f0f4f7", font=("Segoe UI", 10))
style.configure("TButton", font=("Segoe UI", 10, "bold"))
style.configure("TEntry", font=("Segoe UI", 10))

notebook = ttk.Notebook(root)
notebook.pack(padx=10, pady=10, expand=True)



aba_cliente = ttk.Frame(notebook)
notebook.add(aba_cliente, text="👤 Cliente")

ttk.Label(aba_cliente, text="Nome do Cliente:").pack(pady=5)
entry_nome = ttk.Entry(aba_cliente, width=40)
entry_nome.pack()

ttk.Label(aba_cliente, text="Telefone:").pack(pady=5)
entry_telefone = ttk.Entry(aba_cliente, width=40)
entry_telefone.pack()

def cadastrar_cliente():
    nome = entry_nome.get()
    telefone = entry_telefone.get()
    if nome and telefone:
        cliente = Cliente(nome, telefone)
        clinica.cadastrar_cliente(cliente)
        messagebox.showinfo("Sucesso", f"Cliente {nome} cadastrado!")
        entry_nome.delete(0, tk.END)
        entry_telefone.delete(0, tk.END)
    else:
        messagebox.showwarning("Erro", "Preencha todos os campos.")

ttk.Button(aba_cliente, text="Cadastrar Cliente", command=cadastrar_cliente).pack(pady=10)


aba_animal = ttk.Frame(notebook)
notebook.add(aba_animal, text="🐶 Animal")

ttk.Label(aba_animal, text="Nome do Animal:").pack(pady=5)
entry_nome_animal = ttk.Entry(aba_animal, width=40)
entry_nome_animal.pack()

ttk.Label(aba_animal, text="Idade:").pack(pady=5)
entry_idade_animal = ttk.Entry(aba_animal, width=40)
entry_idade_animal.pack()

ttk.Label(aba_animal, text="Espécie:").pack(pady=5)
var_especie = tk.StringVar(value="Cachorro")
ttk.Combobox(aba_animal, textvariable=var_especie, values=["Cachorro", "Gato", "Outro"], width=37).pack()

ttk.Label(aba_animal, text="Nome do Cliente (Tutor):").pack(pady=5)
entry_cliente_animal = ttk.Entry(aba_animal, width=40)
entry_cliente_animal.pack()

def adicionar_animal():
    nome_animal = entry_nome_animal.get()
    idade = entry_idade_animal.get()
    especie = var_especie.get()
    cliente_nome = entry_cliente_animal.get()

    cliente = next((c for c in clinica.clientes if c.nome == cliente_nome), None)
    if cliente and nome_animal and idade.isdigit():
        idade = int(idade)
        if especie == "Cachorro":
            animal = Cachorro(nome_animal, idade)
        elif especie == "Gato":
            animal = Gato(nome_animal, idade)
        else:
            animal = Animal(nome_animal, idade)
        cliente.adicionar_animal(animal)
        messagebox.showinfo("Sucesso", f"Animal {nome_animal} adicionado ao cliente {cliente_nome}.")
    else:
        messagebox.showwarning("Erro", "Verifique os dados e se o cliente existe.")

ttk.Button(aba_animal, text="Adicionar Animal", command=adicionar_animal).pack(pady=10)



aba_consulta = ttk.Frame(notebook)
notebook.add(aba_consulta, text="📅 Consulta")

ttk.Label(aba_consulta, text="Nome do Animal:").pack(pady=5)
entry_consulta_animal = ttk.Entry(aba_consulta, width=40)
entry_consulta_animal.pack()

ttk.Label(aba_consulta, text="Data (dd/mm/aaaa hh:mm):").pack(pady=5)
entry_data = ttk.Entry(aba_consulta, width=40)
entry_data.pack()

ttk.Label(aba_consulta, text="Motivo da Consulta:").pack(pady=5)
entry_motivo = ttk.Entry(aba_consulta, width=40)
entry_motivo.pack()

def agendar_consulta():
    nome_animal = entry_consulta_animal.get()
    data_str = entry_data.get()
    motivo = entry_motivo.get()

    animal = None
    for cliente in clinica.clientes:
        for a in cliente.animais:
            if a._nome == nome_animal:
                animal = a
                break

    if animal and data_str and motivo:
        try:
            data = datetime.strptime(data_str, "%d/%m/%Y %H:%M")
            consulta = Consulta(animal, data, motivo)
            clinica.agendar_consulta(consulta)
            messagebox.showinfo("Sucesso", "Consulta agendada!")
        except ValueError:
            messagebox.showerror("Erro", "Formato de data inválido. Use dd/mm/aaaa hh:mm.")
    else:
        messagebox.showwarning("Erro", "Preencha todos os campos corretamente.")

ttk.Button(aba_consulta, text="Agendar Consulta", command=agendar_consulta).pack(pady=10)

def mostrar_consultas():
    consultas = clinica.listar_consultas()
    resultado = "\n".join(consultas) if consultas else "Nenhuma consulta agendada."
    messagebox.showinfo("Consultas Agendadas", resultado)

ttk.Button(aba_consulta, text="Listar Consultas", command=mostrar_consultas).pack(pady=5)


aba_calendario = ttk.Frame(notebook)
notebook.add(aba_calendario, text="📅 Calendário")

ttk.Label(aba_calendario, text="Selecione uma data:").pack(pady=5)
cal = Calendar(aba_calendario, selectmode='day', date_pattern='dd/mm/yyyy')
cal.pack(pady=10)

frame_resultado = ttk.Frame(aba_calendario)
frame_resultado.pack(pady=10)

def mostrar_consultas_data():
    for widget in frame_resultado.winfo_children():
        widget.destroy()

    data_selecionada = datetime.strptime(cal.get_date(), "%d/%m/%Y").date()
    consultas_do_dia = [c for c in clinica.consultas if c.data.date() == data_selecionada]

    if consultas_do_dia:
        ttk.Label(frame_resultado, text=f"Consultas em {data_selecionada.strftime('%d/%m/%Y')}:").pack()
        for c in consultas_do_dia:
            ttk.Label(frame_resultado, text=f"{c.data.strftime('%H:%M')} - {c.animal._nome}: {c.motivo}").pack()
    else:
        ttk.Label(frame_resultado, text="Nenhuma consulta agendada para este dia.").pack()

ttk.Button(aba_calendario, text="Ver Consultas do Dia", command=mostrar_consultas_data).pack(pady=5)



root.mainloop()
