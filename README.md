# 🍖 Planejador de Churrasco

## 💻 Sobre o Projeto
O **Planejador de Churrasco** é um sistema desenvolvido em Python com foco em gerenciamento de eventos. O objetivo da aplicação é organizar a lista de convidados e aplicar regras de negócio em tempo real para calcular o consumo de bebidas e o tipo de alimentação, estruturando os dados de forma eficiente (Lista de Dicionários) antes de um eventual envio para um banco de dados.

## 👨‍💻 Equipe - Grupo 1
* Elias Pereira
* Gabriel Pereira
* Jean Soares
* Jhonatan Cabral

## ⚙️ Como a Solução Funciona
O sistema roda via terminal e interage com o usuário através de um loop contínuo (`while True`). Durante o cadastro de cada convidado, o programa coleta os dados e aplica automaticamente as seguintes **Regras de Negócio**:

1. **Validação de Consumo Alcoólico:** O sistema checa a idade inserida. Menores de 18 anos são classificados automaticamente com a flag de que não pagam/consomem bebida alcoólica.
2. **Preferência Alimentar:** O sistema questiona se o usuário é vegetariano para definir o tipo de cardápio correto (Vegetariana ou Carne).
3. **Estrutura de Dados:** Cada convidado é salvo como um dicionário, e todos são agrupados em uma lista principal.
4. **Geração de Relatório:** Ao digitar `sair`, o loop é encerrado e o sistema processa a lista, imprimindo um relatório final formatado com o status de cada participante.

## 🚀 Como Executar o Projeto
1. Certifique-se de ter o [Python](https://www.python.org/) instalado em sua máquina.
2. Clone este repositório ou baixe o código fonte.
3. Abra o terminal na pasta do projeto e execute o comando:
   ```bash
   python main.py