Sistema de Gerenciamento de Biblioteca

1. Sobre o projeto

O Sistema de Gerenciamento de Biblioteca é uma aplicação desenvolvida em Python com interface de console, cujo objetivo é facilitar o controle de livros, usuários e empréstimos de uma biblioteca.

O sistema permite cadastrar e consultar livros e usuários, registrar empréstimos e devoluções, verificar a disponibilidade de exemplares e identificar empréstimos em atraso.

2. Funcionalidades

Cadastro de livros.

Cadastro de usuários.

Consulta de livros cadastrados.

Consulta de usuários cadastrados.

Registro de empréstimos.

Registro de devoluções.

Consulta de empréstimos.

Consulta de empréstimos atrasados.

Consulta de disponibilidade de livros.

Validação de informações e tratamento de situações inválidas.

3. Tecnologias utilizadas

Linguagem: Python.

Editor de código: Visual Studio Code.

Interface: Terminal/console.

4. Organização do projeto

O projeto está dividido em módulos Python, organizados de acordo com as responsabilidades de cada classe.

main.py: responsável pela execução do sistema e apresentação do menu de opções.

livro.py: contém a classe Livro e os atributos e métodos relacionados aos livros.

usuario.py: contém a classe Usuario e os dados e operações relacionados aos usuários.

emprestimo.py: contém a classe Emprestimo, responsável pelas informações e operações dos empréstimos.

biblioteca.py: contém a classe Biblioteca, responsável pelo gerenciamento dos livros, usuários e empréstimos.

5. Como executar

Instale o Python.

Abra a pasta do projeto no Visual Studio Code.

Abra o terminal integrado.

Execute o comando:

python main.py

Utilize o menu apresentado no terminal para acessar as funcionalidades.

6. Objetivo acadêmico

O desenvolvimento deste projeto permite aplicar conceitos de programação orientada a objetos, criação de classes, atributos, métodos, modularização, estruturas de dados, estruturas condicionais, repetição e tratamento de erros em Python.

7. Testes e Validações

7.1 Execucao do sistema
O sistema foi executado pelo terminal do Visual Studio Code, apresentando o menu principal com todas as funcionalidades disponíveis para interação com o usuário.

![Menu principal](Evidencias/01-menu-principal.png)

7.2 Cadastro de livros
Foi realizado o teste de cadastro de um livro, informando título,
autor, ano de publicação e quantidade de exemplares.
O sistema confirmou o cadastramento com sucesso.

![Cadastro de livro](Evidencias/02-cadastro-livro.png)

7.3 Cadastro de usuario
Foi realizado o teste de cadastro de usuários, com o preenchimento
das informações solicitadas pelo sistema, incluindo nome,
identificação e contato.

O sistema validou as informações e confirmou o cadastramento
do usuário com sucesso.
![Cadastro de usuario](Evidencias/03-cadastro-usuario.png)

7.4 Consulta de livros

Foi realizado o teste de consulta dos livros cadastrados no sistema, permitindo visualizar as informações armazenadas, como título, autor, ano de publicação e quantidade de exemplares.
O teste confirmou que o sistema consegue recuperar e apresentar os dados dos livros cadastrados.

![Consulta de livros](Evidencias/04-consulta-livros.png)

7.5 Consulta de usuários

Foi realizado o teste de consulta dos usuários cadastrados no sistema, permitindo visualizar as informações armazenadas, como nome, identificação e contato.
O teste confirmou que o sistema consegue recuperar e apresentar corretamente os dados dos usuários registrados.

![Consulta de usuários](Evidencias/05-consulta-usuarios.png)

7.6 Registro de empréstimos

Foi realizado o teste de registro de empréstimos, selecionando um usuário previamente cadastrado e um livro disponível no sistema.
O teste permitiu verificar o funcionamento do processo de empréstimo e o registro das informações correspondentes.

![Registro de empréstimo](Evidencias/06-registro-emprestimo.png)

7.7 Registro de devoluções

Foi realizado o teste de registro de devolução de um livro emprestado. O sistema identificou o empréstimo correspondente e registrou a devolução, atualizando a situação do livro no sistema.
O teste permitiu verificar o funcionamento do processo de devolução e a atualização das informações do empréstimo.

![Registro de devolução](Evidencias/07-registro-devolucao.png)


7.8 Consulta de empréstimos

Foi realizado o teste de consulta dos empréstimos registrados no sistema, permitindo visualizar as informações relacionadas aos livros emprestados e aos usuários responsáveis.
O teste permitiu verificar a recuperação e a apresentação dos registros de empréstimos armazenados.(no caso nao ha)

![Consulta de empréstimos](Evidencias/08-consulta-emprestimos.png)

7.9 Consulta de disponibilidade

Foi realizado o teste de consulta da disponibilidade dos livros cadastrados no sistema, permitindo verificar a quantidade de exemplares disponíveis para empréstimo.
O teste permitiu confirmar se o sistema apresenta corretamente a situação de disponibilidade dos livros.

![Consulta de disponibilidade](Evidencias/10-consulta-disponibilidade.png)