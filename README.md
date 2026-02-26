# 📦 Sistema de Controle de Estoque em Python

## 📌 Descrição do Projeto

Este projeto consiste no desenvolvimento de um **Sistema Simples de Controle de Estoque**, implementado em **Python**, executado em modo console.

A aplicação foi desenvolvida com foco na organização, validação de dados e boas práticas de programação, utilizando estruturas fundamentais como **funções, listas e dicionários**.

O sistema permite o cadastro de produtos e o cálculo da quantidade total armazenada em estoque, atendendo às necessidades básicas de uma pequena loja.

---

## 🎯 Objetivo

Desenvolver uma solução simples, funcional e organizada para controle de estoque, aplicando conceitos fundamentais de programação e demonstrando:

- Estruturação lógica de dados  
- Validação de entradas do usuário  
- Modularização com funções  
- Organização e clareza no código  

Este projeto demonstra domínio de fundamentos essenciais para desenvolvimento backend.

---

## 🛠 Tecnologia Utilizada

- Python 3  
- Execução via Terminal/Console  
- VSCode  

---

## 🗂 Estrutura do Estoque

O estoque é representado por uma **lista de dicionários**, onde cada produto contém:

    {
        "codigo": "001",
        "nome": "Produto A",
        "preco": 10.50,
        "quantidade": 5
    }

Cada produto possui:

- Código (identificador único)
- Nome
- Preço
- Quantidade

Essa estrutura permite organização clara, fácil manipulação e possibilidade de expansão futura.

---

## ⚙️ Funcionalidades

### 1️⃣ Cadastrar Produto

Permite inserir novos produtos no estoque com as seguintes validações:

- Não permite código duplicado
- Não permite preço negativo
- Não permite quantidade negativa
- Trata entradas inválidas (ex: texto no lugar de número)

---

### 2️⃣ Calcular Total de Produtos em Estoque

Realiza a soma das quantidades de todos os produtos cadastrados e exibe o total geral armazenado.

---

## ▶️ Como Executar o Projeto

1. Certifique-se de ter o Python 3 instalado.
2. Clone o repositório ou baixe o arquivo.
3. Abra o projeto no VSCode.
4. No terminal, execute:

    python controle_estoque.py

5. Utilize o menu interativo exibido no console.

---

## 🧠 Conceitos Aplicados

- Estrutura de dados (Lista e Dicionário)
- Modularização com funções
- Estrutura de repetição (`for` e `while`)
- Estrutura condicional (`if`, `elif`, `else`)
- Tratamento de exceções (`try/except`)
- Validação de dados
- Organização e separação de responsabilidades

---

## 📌 Observação

O sistema armazena os dados apenas durante a execução do programa.  
Não há persistência em banco de dados ou arquivos externos.

Projeto com finalidade acadêmica, demonstrando aplicação prática dos fundamentos de programação em Python.

---

## 👨‍💻 Autor

**Vanderson Luiz Cardoso Martins**