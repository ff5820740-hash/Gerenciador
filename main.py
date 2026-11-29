import random 
import string
import customtkinter as ctk
from tkinter import messagebox

# fuçoes do gerenciador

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

    senha = ''.join(random.choice(caracteres) for _ in range(comprimento))
    entry_senha.delete(0, ctk.END)
    entry_senha.insert(0, senha)


def salvar_senha():
    nome_servico = entry_servico.get()
    senha = entry_senha.get()

    if not nome_servico:
        messagebox.showerror('Erro', 'Digite um nome de serviço.')
        return
    
    if not senha:
        messagebox.showerror('Erro', 'Nenhuma senha para ser gerada.')
        return

    nome_arquivo = "senhas.txt"
    with open(nome_arquivo, 'a') as arquivo:
        arquivo.write(f'{nome_servico}:{senha}\n')

        messagebox.showinfo('Sucesso', f'Senha salva para o serviço: {nome_servico}.')
        limpar_campos()

def copiar_senha():
    senha = entry_senha.get()

    if senha:
        root.clipboard_clear()
        root.clipboard_append(senha)
        root.update()
        messagebox.showinfo('Sucesso', 'Senha copiada para área de transferencia.')

    else:
        messagebox.showwarning('Aviso', 'Nenhuma senha gerada para copiar.')

def limpar_campos():
    entry_comprimento.delete(0, ctk.END)
    entry_servico.delete(0, ctk.END)
    entry_senha.delete(0, ctk.END)
    checkbox_letras.select()
    checkbox_numeros.select()
    checkbox_simbolos.select()

# PALETAS DE CORES

temas = {

    'Cinza': {
        'fundo': '#242424',
        'frame': '#303030',
        'entrada': '#454545',
        'texto': '#FFFFFF',
        'secundario': '#BDBDBD',
        'borda': '#606060',
        'botao': '#666666',
        'hover': '#858585'
    },

    'Verde': {
        'fundo': '#10251B',
        'frame': '#193B2A',
        'entrada': '#254B37',
        'texto': '#FFFFFF',
        'secundario': '#B8DCC5',
        'borda': '#397A53',
        'botao': '#238B50',
        'hover': '#32AA68'
    },

    'Azul': {
        'fundo': '#101D35',
        'frame': '#192D4D',
        'entrada': '#263F63',
        'texto': '#FFFFFF',
        'secundario': '#B8D1F0',
        'borda': '#426A9D',
        'botao': '#276CC2',
        'hover': '#3989E5'
    },

    'Vermelho': {
        'fundo': '#301616',
        'frame': '#492020',
        'entrada': '#633030',
        'texto': '#FFFFFF',
        'secundario': '#F0C1C1',
        'borda': '#914747',
        'botao': '#B83232',
        'hover': '#E04B4B'
    }
}

# APLICAR TEMA

def aplicar_tema(nome_tema):

    cores = temas[nome_tema]

    # Janela e painel
    root.configure(fg_color=cores['fundo'])
    frame.configure(fg_color=cores['frame'])

    # Títulos e textos
    label_titulo.configure(
        text_color=cores['texto']
    )

    label_creditos.configure(
        text_color=cores['secundario']
    )

    label_comprimento.configure(
        text_color=cores['texto']
    )

    label_servico.configure(
        text_color=cores['texto']
    )

    label_senha.configure(
        text_color=cores['texto']
    )

    label_tema.configure(
        text_color=cores['texto']
    )

    # Campos de entrada
    entradas = [
        entry_comprimento,
        entry_servico,
        entry_senha
    ]

    for entrada in entradas:
        entrada.configure(
            fg_color=cores['entrada'],
            text_color=cores['texto'],
            border_color=cores['borda']
        )

    # Caixas de seleção
    checkboxes = [
        checkbox_letras,
        checkbox_numeros,
        checkbox_simbolos
    ]

    for checkbox in checkboxes:
        checkbox.configure(
            text_color=cores['texto'],
            fg_color=cores['botao'],
            hover_color=cores['hover'],
            border_color=cores['borda']
        )

    # Botões
    botoes = [
        button_gerar,
        button_salvar,
        button_copiar,
        button_limpar
    ]

    for botao in botoes:
        botao.configure(
            fg_color=cores['botao'],
            hover_color=cores['hover'],
            text_color=cores['texto']
        )

    # Seletor de tema
    menu_tema.configure(
        fg_color=cores['botao'],
        button_color=cores['botao'],
        button_hover_color=cores['hover'],
        text_color=cores['texto'],
        dropdown_fg_color=cores['frame'],
        dropdown_text_color=cores['texto'],
        dropdown_hover_color=cores['botao']
    )

# JANELA PRINCIPAL
ctk.set_appearance_mode("dark")

root = ctk.CTk()
root.title('Gerenciador de Senhas')
root.geometry('580x470')
root.resizable(width=False, height=False)

#Widgets na janela principal
label_titulo = ctk.CTkLabel(
    root,
    text='Gerenciador de Senhas',
    font=('bold', 22)
)

label_titulo.pack(pady=15, padx=20)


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

button_limpar = ctk.CTkButton(frame, text='limpar campos', command=limpar_campos)
button_limpar.grid(row=6, column=0, columnspan=3, pady=10, padx=20, sticky='ew')

# SELETOR DE TEMAS
label_tema = ctk.CTkLabel(
    frame,
    text='Escolher tema:'
)

label_tema.grid(
    row=7, column=0,
    pady=15,
    padx=(20, 5),
    sticky='w'
)

menu_tema = ctk.CTkOptionMenu(
    frame,
    values=['Cinza', 'Verde', 'Azul', 'Vermelho'],
    command=aplicar_tema
)

menu_tema.grid(
    row=7, column=1,
    columnspan=2,
    pady=15,
    padx=(5, 20),
    sticky='ew'
)
# Creditos
label_creditos = ctk.CTkLabel(
    frame,
    text='by @setprogramacao :: 2026 - por Martelos'
)

label_creditos.grid(
    row=8,
    column=0,
    columnspan=3,
    pady=(0, 10)
)

#iniciar aplicacao
menu_tema.set('Cinza')
aplicar_tema('Cinza')

root.mainloop()