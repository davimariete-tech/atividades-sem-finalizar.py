from dataclasses import dataclass

@dataclass
class Dados:
            nome:str
            data:int
            rg:int
            cpf:int

def mostrar_dados(self):
        print(f"{self.nome}, {self.data},  {self.rg}, {self.cpf}" )


lista=[]
QUANTIDADE_DADOS=5
for i in range(QUANTIDADE_DADOS):
        resulte=Dados
        nome=str(input("informe o seu nome:"))
        data=int(input("informe nascimento:"))
        rg=int(input("informe o rg:"))
        cpf=int(input("informe o seu cpf:"))
        lista.append(resulte)


nome_do_arquivo="dados_pessoais.csv"


with open (nome_do_arquivo, "r",ecoding="utf-8") as arquivo:
        for Dados in lista:
           arquivo.write(f"{dados.nome}, {dados.data}, {dados.rg},{dados.cpf}")     
            

    




