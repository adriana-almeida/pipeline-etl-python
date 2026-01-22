---

# 📊 Pipeline ETL em Python com CSV

## 📌 Sobre o Projeto

Este projeto implementa um **pipeline de ETL (Extract, Transform, Load)** utilizando Python e arquivos CSV, com o objetivo de demonstrar na prática como os dados podem ser:

- 📥 Extraídos de uma fonte (arquivo CSV)
- 🔄 Transformados por meio de regras de negócio
- 💾 Carregados novamente em um novo arquivo com informações enriquecidas

O cenário simula uma base de clientes de um banco, onde para cada cliente é gerada uma **mensagem personalizada de educação financeira ou incentivo a investimentos**.

Este projeto foi desenvolvido como parte do desafio da **Santander Dev Week / DIO**, com foco em praticar os conceitos de ETL e manipulação de dados com Python.

---

## 🛠️ Tecnologias Utilizadas

- Python 3
- Pandas
- Script Python
- Arquivos CSV

> ❗ Nenhuma API externa é utilizada neste projeto.

---

## 🗂️ Estrutura do Projeto

```

📁 projeto/
├── clientes.csv                  # Arquivo de entrada
├── pipeline_etl.ipynb            # Código do pipeline ETL
└── clientes_com_mensagens.csv    # Arquivo de saída gerado

```

---

## 📄 Arquivo de Entrada (clientes.csv)

O arquivo CSV contém dados básicos dos clientes, por exemplo:

| id  | nome  | saldo | limite |
| --- | ----- | ----- | ------ |
| 1   | Ana   | 5000  | 2000   |
| 2   | João  | 800   | 1000   |
| 3   | Maria | 150   | 500    |

---

## 🔄 Funcionamento do Pipeline ETL

### 1️⃣ Extract (Extração)

- O programa lê o arquivo `clientes.csv`
- Os dados são carregados em um DataFrame do Pandas

---

### 2️⃣ Transform (Transformação)

- É criada uma **nova coluna chamada `mensagem`**
- Essa mensagem é gerada com base no saldo do cliente:
  - Saldo alto → mensagem de perfil premium
  - Saldo médio → incentivo para investir
  - Saldo baixo → incentivo para começar a investir

---

### 3️⃣ Load (Carregamento)

- Os dados já transformados são salvos em um novo arquivo:

```

clientes_com_mensagens.csv

```

## 📈 Exemplo de Resultado

O arquivo final contém:

- Todos os dados originais
- Uma nova coluna chamada 'mensagem' com conteúdo personalizado para cada cliente

---

## ▶️ Como Executar o Projeto

1. Clone este repositório:

```bash
git clone https://github.com/adriana-almeida/pipeline-etl-python.git

```

2. Instale as dependências:

```bash
pip install pandas
```

3. Execute o notebook ou script Python:

```bash
jupyter notebook pipeline_etl.ipynb
```

ou

```bash
python pipeline_etl.py
```

---

## 🎯 Objetivo Educacional

Este projeto demonstra na prática:

- Como funciona um pipeline de ETL
- Leitura e escrita de arquivos CSV
- Manipulação de dados com Pandas
- Criação de regras de negócio para enriquecimento de dados

---

## ✅ Conclusão

Este projeto apresenta de forma simples e clara o fluxo completo de **Extração, Transformação e Carregamento (ETL)**, sendo uma ótima base para projetos maiores de Engenharia e Ciência de Dados.

---

## 👩‍💻 Autora

Projeto desenvolvido por **Adriana** como parte dos estudos em Análise e Desenvolvimento de Sistemas e Ciência de Dados.

---

⭐ Se você gostou deste projeto, não esqueça de dar uma estrela no repositório!

```

---

## 🧡 Quer que eu:

- Adapte esse README ao **nome exato do seu projeto**?
- Gere o **pipeline_etl.py** pronto?
- Crie o **clientes.csv de exemplo** para você?
- Escreva o **código completo do ETL**?

É só me dizer o que você quer que eu já te entrego pronto.
```
