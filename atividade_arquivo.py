from dataclasses import dataclass

@dataclass
class Paciente:
        nome: str
        idade:int
        peso:float
        altura:float
        cpf:str

        def exibir_dados(self):
                print(f"nome:{self.nome}, \nidade:{self.idade}, peso:{self.peso}, altura:{self.altura}, cpf:{self.cpf}\n")


lista_de_pacientes=[]
QUANTIDADE_DE_PACIENTES=2

for i in range(QUANTIDADE_DE_PACIENTES):
      paciente=Paciente(
         nome=input("digite o seu nome:"),
         idade=int(input("digite a sua idade:")),
         peso=float(input("qual o seu peso:")),
         altura=float(input("informe altura:")),
         cpf=str(input("informe o seu cpf:"))
      )
      lista_de_pacientes.append(paciente)

nome_do_arquivo= "dados_pacientes.csv"

with open(nome_do_arquivo, "r") as arquivo_pacientes:
       for paciente in  lista_de_pacientes:
            arquivo_pacientes.write(
                f"{paciente.nome},{paciente.idade},{paciente.peso},{paciente.altura},{paciente.cpf}\n"
            )

print("dados salvos com sucesso")

print("\nExibindo lista de pacientes:")
for paciente in lista_de_pacientes:
       paciente.exibir_dados()



print("\n exibindo todos os pacientes")

nome_do_arquivo="dados_pacientes.csv"

with open(nome_do_arquivo, "a", encoding="uft-8") as arquivos_pacientes:
             for paciente in lista_de_pacientes:
                arquivo_pacientes.write(f"{paciente.nome}, {paciente.idade}\n")
                print("dados salvos com sucesso")


lista=[]
try:
       with open (nome_do_arquivo,"r",)