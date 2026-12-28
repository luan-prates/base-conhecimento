---
tipo: material
curso: "Analista de Dados"
disciplina: "Airflow na prática: ETL profissional com containers no Docker Compose"
modulo: "DAGS do Aeroporto de Schiphol"
aula: 4
titulo: "Instalação do DBeaver"
duracao: ""
status: material
conteudo_id: 69811
video_id: ""
temas: []
---

# Instalação do DBeaver

[Analista de Dados](../../00-analista-de-dados.md) › [Airflow na prática: ETL profissional com containers no Docker Compose](../da19-airflow-na-pratica-etl-profissional-com.md) › [DAGS do Aeroporto de Schiphol](da19-m03-dags-do-aeroporto-de-schiphol.md)

← [AircraftTypes: Transform](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a03-aircrafttypes-transform.md) · [Criando Banco de Dados: Schiphol_DB](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a05-criando-banco-de-dados-schiphol-db.md) →

Material: <https://drive.google.com/drive/folders/1hOuKIIMroEWOcZDkQPx88vv60ptwtzTl?usp=sharing>

## Conteúdo

Instalação do DBeaver

O **DBeaver** é uma ferramenta robusta e gratuita para a gestão de bancos de dados, bastante empregada por desenvolvedores, analistas e engenheiros de dados. Ele disponibiliza uma interface gráfica de fácil compreensão, que simplifica a conexão com vários sistemas de banco de dados, como PostgreSQL, MySQL, SQLite, entre outros. Isso permite a exploração de tabelas, a execução de consultas SQL e a visualização de resultados de maneira prática e organizada.

Nesta aula, você aprenderá a instalar o **DBeaver Community Edition** em **Windows** e **Linux**. O objetivo é assegurar que você possua um ambiente adequado para trabalhar com bancos de dados de forma profissional, a despeito do sistema operacional que utiliza.

#### Instalação do DBeaver Community Edition no Windows

##### Passo a Passo da Instalação

Antes de Iniciar o processo de instalação visite o site [DBeaver.io](https://dbeaver.io) e baixe o [instalador](https://dbeaver.io/files/dbeaver-ce-latest-x86_64-setup.exe) do DBeaver Community para Windows.

###### 1. Seleção do Idioma

Ao iniciar o instalador, uma janela de seleção de idioma aparecerá:

- Escolha **Português Brasileiro** no menu suspenso.
- Clique em **OK**.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/01_installer_language.png)

###### 2. Boas-Vindas

A tela de boas-vindas será exibida:

- Leia a introdução e clique em **Próximo** para continuar.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/02_bem_vindo.png)

###### 3. Termos da Licença

Revise os termos da licença (baseada na Apache License, Version 2.0):

- Pressione **Page Down** para rolar e ler o documento.
- Se concordar, marque **Eu Concordo**.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/03_eu_concordo.png)

###### 4. Escolha de Usuários

Decida quem usará o DBeaver:

- Selecione **For me (user)** para instalação apenas para o usuário atual (recomendado para uso pessoal).
- Clique em **Próximo**.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/04_current_user.png)

##### 5. Seleção de Componentes

Escolha os componentes a instalar:

- **DBeaver Community** (selecionado por padrão).
- **Include Java** (recomendado, a menos que tenha Java 21 instalado).
- **Reset settings** e **Associate SQLite database files** (opcional).
- Passe o mouse sobre cada item para ver a descrição.
- Clique em **Próximo**.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/05_options.png)

##### 6. Escolha da Pasta de Instalação

Defina o local de instalação:

- O padrão é `C:\Users\<SeuUsuário>\AppData\Local\DBeaver`.
- Clique em **Procurar…** para alterar, se desejar, ou deixe como está.
- Clique em **Próximo**.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/06_local.png)

##### 7. Escolha da Pasta do Menu Iniciar

Defina onde o atalho aparecerá no Menu Iniciar:

- O padrão é **DBeaver Community**.
- Clique em **Instalar** para prosseguir.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/07_menu_iniciar.png)

##### 8. Completando a Instalação

Revise as opções finais:

- Marque **Create Desktop Shortcut** para um atalho na área de trabalho, se desejar.
- Clique em **Concluir** para finalizar a instalação.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/08._concluido.png)

##### Solução para o Problema do Microsoft Defender Exclusion Check

Durante a instalação ou uso do DBeaver, você pode encontrar o seguinte erro relacionado ao Microsoft Defender:![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/09_defender.png)

Este erro ocorre porque o instalador ou o DBeaver não consegue verificar o status do Microsoft Defender, resultando na interrupção do processo. Para resolver isso, siga os passos abaixo dentro do DBeaver:

- No menu superior, selecione **Janela**, depois **Preferências**.
- Na janela de Preferências, expanda **Geral**, em seguida **Iniciar e Encerrar**.
- Marque a caixa sob **Microsoft Defender Exclusion Check** que diz **Skip delete check on startup for all new Eclipse-based installations**
- Clique em **Aplicar e Fechar**.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/10_defender_fix-1024x548.png)

Essa solução desativa a verificação na inicialização, evitando o problema sem afetar a funcionalidade do DBeaver.

#### Instalação do DBeaver Community Edition no Linux

##### Passo a Passo da Instalação

###### 1. Baixar o Arquivo DEB

- Acesse o site oficial de download em [https://dbeaver.io/download/](https://dbeaver.io/download/) e baixe a versão mais recente do arquivo `.deb` (ex.: `dbeaver-ce_25.2.3_amd64.deb`).

###### 2. Instalação

- Navegue até a pasta onde o arquivo foi baixado (geralmente `Downloads`):

```
cd ~/Downloads
sudo apt install ./dbeaver-ce_25.2.3_amd64.deb
```

Depois de instalado DBeaver vai estar disponível no menu “Desenvolvimento”.

---

← [AircraftTypes: Transform](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a03-aircrafttypes-transform.md) · [Criando Banco de Dados: Schiphol_DB](../m03-dags-do-aeroporto-de-schiphol/da19-m03-a05-criando-banco-de-dados-schiphol-db.md) →
