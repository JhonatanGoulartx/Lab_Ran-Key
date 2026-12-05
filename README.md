# 🔐 Ran&Key Lab — Laboratório de Cibersegurança com Python

## 📌 Sobre o projeto

O **Ran&Key Lab** é um projeto educacional desenvolvido em Python como parte dos estudos de cibersegurança do Bootcamp Santander em parceria com a DIO.

O laboratório reúne experimentos práticos relacionados a técnicas presentes no contexto de ameaças digitais, com foco em análise de comportamento, organização de código e boas práticas de segurança:

- **Ransomware:** simulação controlada de criptografia e recuperação de arquivos em ambiente restrito.
- **Keylogger:** estudo de eventos de teclado, tratamento de caracteres, formatação de teclas especiais e controle de buffer/sessão.
- **Comunicação SMTP:** estudo de envio de mensagens via `smtplib` e `MIMEText`, em testes independentes.

O objetivo não foi apenas reproduzir funcionalidades, mas compreender seu funcionamento, identificar limitações, corrigir falhas de implementação e aplicar medidas de segurança durante os testes.

> ⚠️ **Aviso de segurança:** este projeto é exclusivamente educacional. Os experimentos devem ser realizados em ambiente próprio, com arquivos e informações fictícias. Não utilize ferramentas de captura contra terceiros nem publique credenciais, chaves, tokens ou registros contendo dados pessoais.

---

## 🎯 Objetivos do laboratório

- Aplicar conceitos de Python em atividades práticas de cibersegurança.
- Compreender o funcionamento da criptografia simétrica com Fernet.
- Implementar uma simulação controlada de ransomware e sua recuperação.
- Estudar o funcionamento de eventos de teclado (`pynput` e leitura em terminal).
- Corrigir problemas de lógica, concorrência e tratamento de exceções em scripts de laboratório.
- Compreender a comunicação entre aplicações Python e servidores SMTP com STARTTLS.
- Proteger segredos e artefatos sensíveis por meio de variáveis de ambiente e `.gitignore`.

---

## 🧰 Tecnologias e ferramentas

| Tecnologia | Utilização |
|---|---|
| Python 3.13 | Linguagem de programação |
| Cryptography (`Fernet`) | Criptografia e descriptografia simétrica |
| `pathlib` | Manipulação de caminhos e diretórios |
| `datetime` | Registro de data e hora de sessões |
| `pynput` | Estudo de eventos de teclado |
| `smtplib` e `email.mime.text` | Comunicação SMTP e construção de mensagens MIME |
| `threading` (`Timer` e `Lock`) | Temporização e sincronização de tarefas |
| Linux | Ambiente de desenvolvimento e testes |
| Git e GitHub | Versionamento e documentação |

---

# 🔒 PARTE 1 — SIMULAÇÃO DE RANSOMWARE

## 1.1. Objetivo

Desenvolver uma simulação de ransomware utilizando Python e a biblioteca `cryptography` (algoritmo Fernet), demonstrando como arquivos de teste podem ser criptografados e posteriormente recuperados com a chave correspondente.

A operação é restrita à pasta `arquivos_teste`, evitando varreduras ou alterações fora do diretório do experimento.

## 1.2. Estrutura dos arquivos

```text
ransomware/
│
├── .venv/
├── arquivos_teste/
├── criptografar.py
└── descriptografar.py
```

## 1.3. Desenvolvimento e melhorias — Criptografia

Durante a revisão do script de criptografia, foram realizadas melhorias para aumentar a previsibilidade, a organização e a segurança da simulação.

| Alteração | Motivo |
|---|---|
| Caminhos absolutos com `pathlib` | Uso de `Path(__file__).resolve().parent` para não depender do diretório atual de execução. |
| Restrição ao diretório de testes | Limitação da operação à pasta `arquivos_teste`. |
| Filtro por extensão | Atuação apenas sobre arquivos `.txt`. |
| Geração e preservação da chave | Geração da chave Fernet apenas quando inexistente, permitindo a recuperação posterior. |
| Preservação dos originais | Criação de cópias `.txt.enc` sem apagar ou substituir os arquivos originais. |
| Prevenção de sobrescrita | Verificação prévia antes de criar arquivos de saída. |
| Confirmação explícita | Solicitação de confirmação antes de iniciar a criptografia. |

## 1.4. Desenvolvimento e melhorias — Descriptografia

O script de recuperação também recebeu melhorias para preservar os arquivos e permitir a identificação de falhas durante o processo.

| Alteração | Motivo |
|---|---|
| Reutilização da chave | Leitura da chave gerada no laboratório. |
| Restrição a `.txt.enc` | Processamento restrito aos arquivos criptografados em `arquivos_teste`. |
| Preservação dos arquivos `.enc` | Manutenção dos arquivos criptografados para comparação e conferência. |
| Arquivos restaurados separados | Gravação em `.restaurado.txt`, sem sobrescrever os originais. |
| Prevenção de sobrescrita | Verificação antes de gravar o arquivo recuperado. |
| Tratamento de erros | Captura de falhas de chave inválida, leitura e escrita. |
| Confirmação explícita | Solicitação de confirmação antes de executar a recuperação. |

## 1.5. Como executar

Acesse a pasta do projeto:

```bash
cd ransomware
```

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

Instale a dependência:

```bash
python -m pip install cryptography
```

Execute a criptografia:

```bash
python criptografar.py
```

Execute a recuperação:

```bash
python descriptografar.py
```

## 1.6. Resultados esperados

Após a execução dos testes, a estrutura dos arquivos poderá ser semelhante a:

```text
arquivos_teste/
│
├── documento.txt
├── documento.txt.enc
└── documento.txt.restaurado.txt
```

## 1.7. Aprendizados

- Criptografia simétrica com Fernet e importância da gestão de chaves.
- Manipulação de caminhos com `pathlib`.
- Prevenção de sobrescrita de arquivos.
- Tratamento de exceções.
- Importância de backups e procedimentos de recuperação.

---

# ⌨️ PARTE 2 — ESTUDO DE CAPTURA DE TECLAS (`pynput`)

## 2.1. Objetivo

Estudar como aplicações Python recebem e processam eventos de teclado utilizando `pynput`, avaliando caracteres imprimíveis, teclas especiais e organização do código.

## 2.2. Análise da versão inicial e correções

Na versão inicial do exemplo educacional, foram identificados alguns pontos de atenção.

### 1. Condição incorreta no Backspace

O código original utilizava:

```python
elif keyboard.Key.backspace:
```

**Problema:** a condição não comparava a tecla pressionada. Como o objeto da tecla existe, a condição poderia ser avaliada como verdadeira sempre que a execução chegasse àquele bloco.

**Correção conceitual:** utilizar uma comparação explícita, verificando se a tecla recebida corresponde ao Backspace.

```python
key == keyboard.Key.backspace
```

### 2. Abertura repetida de arquivos e caminho relativo

Na versão inicial, o arquivo `log.txt` era aberto em diferentes pontos da função, utilizando um caminho relativo.

**Problema:** o local de criação dependia do diretório atual do terminal, além de haver repetição de operações de escrita.

**Melhoria estudada:** centralizar a responsabilidade de gravação e utilizar `Path(__file__).resolve().parent` quando o fluxo trabalha com um arquivo local.

### 3. Tratamento de `key.char`

Em determinadas situações, `key.char` pode retornar `None`, em vez de gerar uma exceção `AttributeError`.

**Problema:** assumir que todo evento possui um caractere válido pode provocar falhas inesperadas.

**Melhoria estudada:** utilizar `getattr(key, "char", None)` para verificar a disponibilidade do atributo antes de utilizá-lo.

### 4. Tratamento de teclas especiais

Teclas não imprimíveis, como espaço, Enter, Tab, Backspace e Esc, precisam de tratamento específico.

**Melhoria estudada:** separar a identificação e a formatação dos eventos, permitindo um comportamento mais previsível e facilitando a manutenção.

## 2.3. Organização do código revisado

| Recurso | Finalidade |
|---|---|
| `formatar_tecla()` | Padronizar a representação de eventos de teclado em texto. |
| `on_press()` | Receber eventos do listener e tratar exceções. |
| `main()` | Organizar o ponto de entrada e o encerramento do programa. |
| `KeyboardInterrupt` | Permitir encerramento controlado pelo terminal. |
| `pathlib` | Organizar caminhos de arquivos locais. |
| `datetime` | Registrar informações temporais das sessões. |

## 2.4. Limitações do ambiente

O funcionamento de ferramentas de eventos de teclado depende do ambiente operacional, das permissões e da sessão gráfica.

Em ambientes Linux, a captura global com `pynput` pode depender de uma sessão gráfica compatível, como X11, e não necessariamente funcionar em contêineres Linux ou ambientes isolados.

Para manter o experimento seguro, a versão destinada à publicação deve ser limitada à sessão de laboratório, sem monitoramento indiscriminado de outros aplicativos.

---

# 📧 PARTE 3 — TEMPORIZAÇÃO, BUFFER E COMUNICAÇÃO SMTP

## 3.1. Objetivo

Estudar conceitos de temporização, sincronização de tarefas e comunicação com servidores de e-mail utilizando Python.

Os principais recursos abordados são:

- `threading.Lock`: sincronização de acesso a dados compartilhados.
- `threading.Timer`: agendamento de execuções.
- `smtplib`: comunicação com servidores SMTP.
- `MIMEText`: construção de mensagens.
- `STARTTLS`: estabelecimento de conexão protegida.

O teste de e-mail é independente da captura de teclado e utiliza uma mensagem fixa para uma conta de laboratório.

## 3.2. Melhorias estudadas na implementação SMTP

| Alteração | Motivo |
|---|---|
| Segredos fora do código-fonte | Utilização de variáveis de ambiente para evitar credenciais diretamente no script. |
| Sincronização com `Lock` | Estudo de acesso seguro a dados compartilhados entre threads. |
| Limite de buffer | Controle da quantidade de dados mantidos em memória. |
| Tratamento de falhas | Identificação de problemas de conexão e autenticação. |
| Gerenciamento da conexão SMTP | Utilização de gerenciamento de contexto para organizar a conexão. |
| Timeout | Evitar que uma tentativa de conexão permaneça aguardando indefinidamente. |
| Gerenciamento de temporizadores | Estudo do encerramento controlado de tarefas agendadas. |

**Importante:** essas técnicas de sincronização e temporização são conceitos de programação concorrente. O teste publicado de SMTP utiliza uma mensagem fixa, sem encaminhamento automático de dados capturados de outros aplicativos.

## 3.3. Configuração por variável de ambiente

Exemplo de configuração no Linux:

```bash
export LAB_EMAIL_ORIGEM="seuemail@gmail.com"
export LAB_EMAIL_DESTINO="seuemail@gmail.com"
export LAB_SENHA_EMAIL="SUA_SENHA_DE_APP"
```

Execute o módulo independente:

```bash
python email.py
```

As credenciais devem permanecer fora do código-fonte e do repositório público.

---

# 🛡️ PARTE 4 — SEGURANÇA, AMBIENTE E BOAS PRÁTICAS

## 4.1. Medidas adotadas

| Área | Medida |
|---|---|
| Criptografia | Execução restrita à pasta `arquivos_teste`. |
| Arquivos originais | Preservação durante a simulação. |
| Chave criptográfica | Não versionar `chave.key` no GitHub. |
| Credenciais e segredos | Utilização de variáveis de ambiente. |
| Concorrência | Estudo de sincronização com `Lock`. |
| Comunicação SMTP | Uso de STARTTLS e timeout. |
| Temporização | Encerramento controlado de tarefas. |
| Versionamento | Exclusão de arquivos sensíveis e temporários via `.gitignore`. |

## 4.2. Arquivos que não devem ser publicados

- `.venv/`
- `chave.key`
- `.env`
- Senhas de aplicativos ou chaves de API.
- Logs (`*.log`, `log.txt`) com informações pessoais.
- Arquivos de teste contendo dados reais.
- Arquivos temporários ou de cache (`__pycache__/`).

## 4.3. Observações sobre o ambiente Linux e Python

Garanta que as dependências, como `pynput` e `cryptography`, estejam instaladas no mesmo interpretador Python utilizado para executar os scripts.

Ao utilizar ambientes virtuais (`.venv`), ative o ambiente antes de instalar dependências ou executar os programas.

---

# 📸 PARTE 5 — EVIDÊNCIAS

As capturas de tela dos testes estão organizadas na pasta `images/`.

### 🔒 Ransomware

- Criação dos arquivos `.txt.enc`.
- Execução da descriptografia.
- Comparação entre o arquivo original e o arquivo recuperado.

### ⌨️ Estudo de eventos de teclado

- Execução em ambiente de teste.
- Demonstração do tratamento de caracteres e teclas especiais.
- Encerramento controlado da sessão.

### 📧 SMTP

- Configuração das variáveis de ambiente.
- Conexão utilizando STARTTLS.
- Recebimento da mensagem de teste na conta de laboratório.

---

# 📚 CONCLUSÃO

O **Ran&Key Lab** permitiu consolidar na prática conceitos de criptografia simétrica com Fernet, manipulação de arquivos com `pathlib`, tratamento de eventos de teclado, concorrência com `threading` e comunicação SMTP segura.

Mais do que testar funcionalidades relacionadas a ameaças digitais, o projeto reforçou a importância de corrigir erros de lógica, organizar responsabilidades, isolar segredos, tratar falhas de execução e documentar com fidelidade o comportamento de cada módulo.

A experiência também contribuiu para compreender como determinadas técnicas podem ser utilizadas em atividades maliciosas e por que a aplicação de limites, controles e boas práticas é fundamental durante o desenvolvimento de ferramentas de segurança.

---

**Projeto educacional desenvolvido durante o Bootcamp Santander em parceria com a DIO.**
