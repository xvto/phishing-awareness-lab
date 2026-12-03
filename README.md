# 🔐 Phishing Awareness Lab — Simulação de Phishing

![Status](https://img.shields.io/badge/Status-Concluído-success)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Linux](https://img.shields.io/badge/OS-Kali%20Linux-557C94)
![Projeto](https://img.shields.io/badge/Finalidade-Educacional-orange)

## 📌 Sobre o projeto

Este laboratório foi desenvolvido como parte dos meus estudos de Cybersegurança, com foco em Blue Team e preparação para atuação como **Analista SOC Nível 1**.

O projeto consiste na criação de uma página fictícia de autenticação que simula um cenário de phishing em ambiente local e controlado.

A aplicação demonstra como informações inseridas em um formulário podem ser transmitidas ao servidor por meio de requisições HTTP e registradas no terminal.

O objetivo é compreender o funcionamento técnico de uma simulação de phishing e os riscos associados à exposição de credenciais.

## 🎯 Objetivos

- Compreender o funcionamento de páginas de autenticação.
- Simular um cenário educacional de phishing.
- Entender a comunicação entre cliente e servidor.
- Analisar requisições HTTP POST.
- Trabalhar com transmissão de dados em formato JSON.
- Observar o registro de eventos no servidor.
- Identificar riscos relacionados à exposição de credenciais.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Kali Linux | Ambiente de laboratório |
| Python 3 | Desenvolvimento do servidor HTTP |
| HTML5 | Estrutura da página |
| CSS3 | Estilização da interface |
| JavaScript | Envio dos dados do formulário |
| JSON | Formato de transmissão dos dados |
| HTTP | Comunicação cliente-servidor |

## 🏗️ Estrutura do projeto

```text
phishing-awareness-lab/
│
└── portal-lab/
    ├── evidencias/
    │   ├── README.md
    │   ├── portal.png
    │   ├── servidor.png
    │   └── evento.png
    │
    ├── index.html
    ├── server.py
    └── README.md
```

## ⚙️ Como funciona

### 1. Página de autenticação

Foi desenvolvida uma interface fictícia utilizando HTML e CSS, contendo campos de usuário e senha.

### 2. Envio dos dados

O JavaScript intercepta o envio do formulário e utiliza `fetch()` para realizar uma requisição HTTP POST ao endpoint `/event`.

Os dados são organizados em JSON antes de serem enviados ao servidor.

### 3. Servidor Python

Foi utilizado o módulo `http.server` para implementar um servidor HTTP personalizado.

O servidor possui dois métodos principais:

- `do_GET()`: disponibiliza a página HTML ao navegador.
- `do_POST()`: recebe e processa os dados enviados pelo formulário.

### 4. Registro de eventos

Após o envio do formulário, o servidor registra no terminal:

- Data e horário da tentativa;
- Usuário fictício;
- Senha fictícia;
- Tipo de evento registrado.

A demonstração evidencia como credenciais podem ficar expostas quando são transmitidas e registradas sem proteção adequada.

## ▶️ Como executar o laboratório

### Pré-requisitos

- Kali Linux ou ambiente Linux compatível.
- Python 3 instalado.
- Navegador web.

### Executando

Entre na pasta do laboratório:

```bash
cd portal-lab
```

Inicie o servidor:

```bash
python3 server.py
```

O terminal apresentará:

```text
Laboratório iniciado em http://127.0.0.1:8000
```

Acesse pelo navegador:

```text
http://127.0.0.1:8000
```

Preencha o formulário utilizando exclusivamente dados fictícios e observe o registro do evento no terminal.

## 🧠 Conhecimentos desenvolvidos

Durante a construção deste laboratório, foram praticados conceitos de:

- Engenharia social;
- Phishing;
- Comunicação cliente-servidor;
- Requisições HTTP GET e POST;
- Manipulação de formulários HTML;
- JavaScript e Fetch API;
- Processamento de JSON em Python;
- Desenvolvimento de servidor HTTP;
- Registro e análise de eventos;
- Segurança de credenciais.

## 🛡️ Relação com SOC Nível 1

O laboratório ajuda a compreender situações que podem aparecer em uma investigação de segurança, como:

- Acesso a páginas suspeitas;
- Submissão de formulários;
- Exposição de credenciais;
- Tentativas de autenticação;
- Necessidade de análise e correlação de eventos.

Em um ambiente corporativo, eventos dessa natureza podem ser investigados utilizando logs de proxy, DNS, firewall, SIEM e ferramentas EDR.

## 📸 Evidências

As capturas de tela do laboratório estão disponíveis na pasta [`evidencias/`](evidencias/).

Elas documentam a interface desenvolvida, a execução do servidor Python e o registro dos eventos.

## ⚠️ Aviso de segurança

Este projeto foi desenvolvido exclusivamente para fins educacionais, em ambiente local e controlado.

O servidor utiliza `127.0.0.1`, limitando o acesso ao próprio computador.

A demonstração registra a senha fictícia em texto puro no terminal para evidenciar o risco de exposição de credenciais. Esse comportamento não deve ser utilizado em sistemas reais.

Não utilize credenciais verdadeiras, páginas de terceiros ou dados de outras pessoas. Não exponha o servidor publicamente.

## 👨‍💻 Autor

Projeto pessoal desenvolvido durante meus estudos de Cybersegurança, com foco em Blue Team e preparação para oportunidades de **SOC Nível 1**.

**Objetivo profissional:** desenvolver conhecimentos práticos em monitoramento, análise de eventos, investigação de incidentes e resposta a ameaças.
