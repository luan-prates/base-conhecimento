---
tipo: material
curso: "Analista de Dados"
disciplina: "Airflow na prática: ETL profissional com containers no Docker Compose"
modulo: "Airflow na Prática"
aula: 3
titulo: "Máquina Virtual"
duracao: ""
status: material
conteudo_id: 69784
video_id: ""
temas: []
---

# Máquina Virtual

[Analista de Dados](../../00-analista-de-dados.md) › [Airflow na prática: ETL profissional com containers no Docker Compose](../da19-airflow-na-pratica-etl-profissional-com.md) › [Airflow na Prática](da19-m01-airflow-na-pratica.md)

← [Airflow e Arquitetura](../m01-airflow-na-pratica/da19-m01-a02-airflow-e-arquitetura.md) · [Docker Desktop](../m01-airflow-na-pratica/da19-m01-a04-docker-desktop.md) →

Material: <https://drive.google.com/drive/folders/1hOuKIIMroEWOcZDkQPx88vv60ptwtzTl?usp=sharing>

## Conteúdo

Este aula guiará você passo a passo na importação de um **appliance** no VirtualBox, usando uma máquina virtual chamada “Airflow”. Siga as instruções abaixo com base nas capturas de tela fornecidas. No final, você terá uma máquina virtual que pode ser utilizada ao longo do projeto.

#### Passo 1: Iniciando o VirtualBox

- Abra o VirtualBox e clique em **“Arquivo” > “Importar Appliance”** no menu superior.
- A janela “Appliance para importar” será aberta.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/01_main-1.png)

#### Passo 2: Importando o Appliance

- Na janela “Appliance para importar”, especifique o arquivo do appliance:
- Origem: Sistema de Arquivos Local
- Arquivo: Selecione o arquivo `.ova` (ex.: `Z:\Airflow-v7.2.ova`).
- Após selecionar o arquivo, clique em **“Próximo”** para avançar com a importação.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/02_importar.png)

#### Passo 3: Configurando o Appliance

- Na janela “Configurações do Appliance”, você verá os detalhes da máquina virtual a ser importada (ex.: “Airflow”).
- Verifique as configurações como:
- Nome: Airflow
- Tipo de Sistema Operacional: Ubuntu (64-bit)
- Memória RAM: 10240 MB.
- Clique em **“Finalizar”** para prosseguir.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/03_configuracoes.png)

#### Passo 4: Visualizando e Finalizando

- Após a importação, a máquina virtual aparecerá na lista do VirtualBox.
- Clique em **“Detalhes”** para verificar as configurações (ex.: memória, disco, rede).
- Se tudo estiver correto, a máquina estará pronta para uso.

![imagem](https://hub.asimov.academy/wp-content/uploads/2025/12/04_importado-1.png)

#### Dicas Adicionais

- Certifique-se de que o arquivo `.ova` está acessível no caminho especificado.
- Você pode ajustar as configurações globais ou de máquina a qualquer momento após a importação.

---

← [Airflow e Arquitetura](../m01-airflow-na-pratica/da19-m01-a02-airflow-e-arquitetura.md) · [Docker Desktop](../m01-airflow-na-pratica/da19-m01-a04-docker-desktop.md) →
