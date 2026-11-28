import random 
import string
import customtkinter as ctk
from tkinter import messagebox


def gerar_senha():
    try:
        comprimento = int(entry_comprimento.get())
        if comprimento <= 0:
            raise ValueError("O comprimento deve ser maior que zero")
    except ValueError:
        messagebox.showerror('Erro', 'Digite um numero valido para o comprimento da senha.')
        return

    caracteres = ''
    if checkbox_letras.get():
        caracteres += string.ascii_letters
    if checkbox_numeros.get():
        caracteres += string.digits
    if checkbox_simbolos.get():
        caracteres += "!@#$%¨&*()^><+-_~"

    if not caracteres:
        messagebox.showwarning('Aviso', 'Selecione ao menos um tipo de caracter!!')
        return

def salvar_senha():
    ...


def copiar_senha():
    ...


#janela principal
root = ctk.CTk()
root.title('Gerenciador de Senhas')
root.geometry('580x470')
root.resizable(width=False, height=False)

#Widgets na janela principal
ctk.CTkLabel(root, text='Gerenciador de Senhas', font=('bold', 22)).pack(pady=20, padx=20)

frame = ctk.CTkFrame(root)
frame.pack(padx=20, fill='both', expand=True)

ctk.CTkLabel(root, text='Desenvolvido por Martelos :: 2026').pack(pady=20)

#Widgets dentro do frame
#Cumprimento da senha
label_comprimento = ctk.CTkLabel(frame, text='Comprimento da senha:')
label_comprimento.grid(row=0, column=0, pady=(10, 0), padx=(20, 5), sticky='w')
entry_comprimento = ctk.CTkEntry(frame, width=200)
entry_comprimento.grid(row=1, column=0, pady=(0, 10), padx=(20, 5), sticky='w')

#Nome do servico
label_servico = ctk.CTkLabel(frame, text='Nome do Servico:')
label_servico.grid(row=0, column=1, pady=(10, 0), padx=(5, 20), sticky='w')
entry_servico = ctk.CTkEntry(frame, width=200)
entry_servico.grid(row=1, column=1, columnspan=2, pady=(0, 10), padx=(5, 20), sticky='ew')

#tipos de caracteres
checkbox_letras = ctk.CTkCheckBox(frame, text='Incluir letras')
checkbox_letras.grid(row=2, column=0, pady=10, padx=(20, 5), sticky='w')
checkbox_letras.select()

checkbox_numeros = ctk.CTkCheckBox(frame, text='Incluir numeros')
checkbox_numeros.grid(row=2, column=1, pady=10, padx=(5, 5), sticky='w')
checkbox_numeros.select()

checkbox_simbolos = ctk.CTkCheckBox(frame, text='Incluir simbolos')
checkbox_simbolos.grid(row=2, column=2, pady=10, padx=(5, 20), sticky='w')
checkbox_simbolos.select()

# senha gerada
label_senha = ctk.CTkLabel(frame, text='senha gerada:')
label_senha.grid(row=3, column=0, pady=(30, 0), padx=20, sticky='w')
entry_senha = ctk.CTkEntry(frame, width=200, font=('bold', 18))
entry_senha.grid(row=4, column=0, columnspan=3, pady=(0, 30), padx=20, sticky='ew')

#botoes
button_gerar = ctk.CTkButton(frame, text='Gerar senha', command=gerar_senha)
button_gerar.grid(row=5, column=0, pady=10, padx=(20, 5), sticky='ew')

button_salvar = ctk.CTkButton(frame, text='salvar senha', command=salvar_senha)
button_salvar.grid(row=5, column=1, pady=10, padx=(5, 5), sticky='ew')

button_copiar = ctk.CTkButton(frame, text='copiar senha', command=copiar_senha)
button_copiar.grid(row=5, column=2, pady=10, padx=(5, 20), sticky='ew')

button_limpar = ctk.CTkButton(frame, text='limpar campos', command=copiar_senha)
button_limpar.grid(row=6, column=0, columnspan=3, pady=10, padx=20, sticky='ew')


#iniciar aplicacao
root.mainloop()