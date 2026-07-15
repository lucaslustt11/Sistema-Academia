# Sistema de Academia

## Trabalho Final - Algoritmos e Lógica de Programação

**Instituto Federal de Educação, Ciência e Tecnologia do Piauí (IFPI) - Campus Corrente**

**Curso:** Análise e Desenvolvimento de Sistemas (ADS)

**Aluno:** Lucas Lustosa

**Tema:** Sistema de Academia

---

## Objetivo

Desenvolver um sistema de gerenciamento para uma academia utilizando Python, aplicando os conteúdos estudados durante a disciplina, como funções, listas, dicionários, estruturas de repetição, estruturas de decisão, manipulação de datas e persistência de dados em arquivos `.txt`.

---

## Funcionalidades

O sistema possui as seguintes funcionalidades:

- Cadastro, listagem, alteração e exclusão de clientes.
- Cadastro, listagem, alteração e exclusão de planos.
- Cadastro, listagem, alteração e exclusão de instrutores.
- Cadastro, listagem, alteração e exclusão de modalidades.
- Realização de matrículas.
- Controle de acesso dos alunos.
- Renovação e cancelamento de matrículas.
- Relatório de matrículas ativas.
- Relatório de alunos inadimplentes.
- Persistência de dados utilizando arquivos `.txt`.

---

## Regras de negócio

- O valor da matrícula é calculado de acordo com o plano escolhido e a quantidade de modalidades.
- Modalidades no horário reduzido recebem desconto no valor final.
- A data de vencimento é calculada automaticamente conforme a duração do plano.
- O acesso do aluno é bloqueado quando a matrícula estiver vencida.

---

## Tecnologias utilizadas

- Python 3
- Visual Studio Code

---

## Estrutura do projeto

```
Academia/
│
├── main.py
└── README.md
```

Durante a execução do programa serão criados automaticamente os arquivos:

- clientes.txt
- planos.txt
- instrutores.txt
- modalidades.txt
- matriculas.txt

Esses arquivos são utilizados para armazenar os dados cadastrados.

---

## Como executar

1. Abra o projeto no Visual Studio Code.
2. Execute o arquivo `main.py`.
3. Utilize o menu para acessar as funcionalidades do sistema.

---

## Observação

Este projeto foi desenvolvido como trabalho final da disciplina de Algoritmos e Lógica de Programação.