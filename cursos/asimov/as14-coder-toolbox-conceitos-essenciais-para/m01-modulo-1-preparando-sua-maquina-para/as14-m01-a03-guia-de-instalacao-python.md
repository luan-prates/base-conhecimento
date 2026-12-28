---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Coder Toolbox - Conceitos essenciais para programar com IA"
modulo: "Módulo 1 - Preparando sua máquina para programar com IA"
aula: 3
titulo: "Guia de Instalação – Python"
duracao: ""
status: material
conteudo_id: 83991
video_id: ""
temas: []
---

# Guia de Instalação – Python

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Coder Toolbox - Conceitos essenciais para programar com IA](../as14-coder-toolbox-conceitos-essenciais-para.md) › [Módulo 1 - Preparando sua máquina para programar com IA](as14-m01-modulo-1-preparando-sua-maquina-para.md)

← [Setup inicial do Cursor e rodando nosso primeiro script](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a02-setup-inicial-do-cursor-e-rodando-nosso-primeiro.md) · [Guia de Instalação – Cursor](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a04-guia-de-instalacao-cursor.md) →

Material: <https://drive.google.com/file/d/1P_XtmsF-DtwOBv0iTt_RvPygKnnahYf3/view?usp=sharing>

## Conteúdo

O Python é uma das linguagens de programação mais populares e versáteis da atualidade, usada em automação, análise de dados, inteligência artificial e desenvolvimento web. A seguir, veja como instalar o Python em cada sistema operacional.

#### Instalando no Windows

**Passo 1 — Baixe e Execute o Instalador**

Acesse [python.org](https://www.python.org/) e vá até a seção de downloads. O site identifica automaticamente que você está no Windows e sugere a versão mais recente para download.

Abra o arquivo baixado. Na primeira tela do instalador, marque a opção **“Add python.exe to PATH”** antes de continuar, isso garante que o Windows reconheça o comando `python` em qualquer pasta do sistema.

Clique em **“Install Now”** e aguarde a conclusão da instalação.

Na tela final do instalador, você encontrará a opção para “Desabilitar o limite de comprimento de caminhos” do Windows. Isso é recomendado para evitar problemas com caminhos de arquivos muito longos que podem ocorrer durante o uso do Python.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/img01-1024x768.png)

**Passo 3 — Verifique a Instalação**

Abra o Prompt de Comando (CMD) e digite `python`. Se tudo estiver certo, o console do Python será aberto mostrando a versão instalada.

#### Instalando no macOS

**Passo 1 — Baixe o Instalador**

Acesse [python.org](https://www.python.org/) e vá até a seção de downloads. O site identifica automaticamente o macOS e sugere a versão mais recente para download.

Abra o arquivo baixado e siga o assistente de instalação. Diferente do Windows, o instalador do Mac não possui opções adicionais para marcar, basta seguir as telas padrão.

**Passo 2 — Instale os Certificados SSL**

Ao final da instalação, abra a pasta **Aplicativos → Python 3.xx** e execute o arquivo **“Install Certificates.command”**. Esse passo é essencial para que o Python consiga fazer conexões seguras com a internet. Basta dar um duplo clique em cima do arquivo e aguardar até o processo estar concluído.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/img02.png)

> ⚠️ **Atenção:** esse passo é exclusivo do macOS e é de extrema importância. Sem ele, comandos como `pip install` podem falhar por erro de certificado.

**Passo 3 — Verifique a Instalação**

Abra o Terminal e digite `python3`. O console do Python deve abrir, confirmando que a instalação foi concluída com sucesso.

#### Instalando no Linux a Partir do Código-Fonte

No Linux, o Python costuma ser instalado via terminal, compilando o código-fonte e por isso não há telas gráficas nesse processo.

**Passo 1 — Baixe e Extraia o Código-Fonte**

Acesse [python.org](https://www.python.org/), na aba de downloads procure por “Python Source” e baixe o arquivo compactado. No terminal, extraia-o e entre na pasta gerada:

```
tar -xf Python-3.12.0.tar.xz

cd Python-3.12.0
```

```
tar -xf Python-3.12.0.tar.xzcd Python-3.12.0
```

**Passo 2 — Instale as Dependências de Compilação**

No Ubuntu/Debian, instale as dependências necessárias com:

```
sudo apt-get install build-essential gdb lcov pkg-config \

libbz2-dev libffi-dev libgdbm-dev libgdbm-compat-dev liblzma-dev \

libncurses5-dev libreadline6-dev libsqlite3-dev libssl-dev \

lzma lzma-dev tk-dev uuid-dev zlib1g-dev
```

```
sudo apt-get install build-essential gdb lcov pkg-config \libbz2-dev libffi-dev libgdbm-dev libgdbm-compat-dev liblzma-dev \libncurses5-dev libreadline6-dev libsqlite3-dev libssl-dev \lzma lzma-dev tk-dev uuid-dev zlib1g-dev
```

```
```

**Passo 3 — Compile e Instale**

Configure e compile o Python:

```
sudo ./configure

sudo make -j "$(nproc)"
```

```
sudo ./configuresudo make -j "$(nproc)"
```

```
Depois, escolha uma das duas formas de instalação:
```

- `sudo make install` — instala e sobrescreve o comando `python3` do sistema.
- `sudo make altinstall` — instala sem sobrescrever, ficando disponível como `python3.xx` (recomendada).

**Passo 4 — Verifique a Instalação**

Caso tenha escolhido a primeira opção, abra o Terminal e digite `python3`. O console do Python deve abrir, confirmando que a instalação foi concluída com sucesso.

Caso tenha escolhido a segunda opção, use `which python3.xx` (ajustando a versão instalada) para confirmar o caminho da instalação, ou execute `python3.xx` diretamente no terminal para abrir o console do Python.

#### Instalando o pip e o uv

Com o Python instalado, o próximo passo é configurar as ferramentas usadas para instalar e gerenciar pacotes: o **pip**, gerenciador padrão do Python, e o **uv**, um gerenciador moderno e extremamente rápido.

**O pip**

O pip já vem incluído automaticamente quando o Python é instalado pelo instalador oficial. Para verificar se ele está funcionando, abra o terminal (CMD no Windows ou Terminal no macOS/Linux) e digite:

```
# No Windows:
pip --version

# No macOS/Linux:
python3 -m pip --version
```

```
# No Windows:pip --version# No macOS/Linux:python3 -m pip --version
```

**O uv**

O uv é um gerenciador de pacotes e projetos Python escrito em Rust, conhecido por ser de 10 a 100 vezes mais rápido que o pip tradicional. Ele pode ser instalado de diferentes formas, mas como o pip já está instalado, você também pode instalar o uv diretamente com ele:

```
pip install uv

# E verifique com:
uv --version
```

```
pip install uv# E verifique com:uv --version
```

Se o número da versão for exibido, o uv foi instalado com sucesso e já está pronto para gerenciar seus pacotes e ambientes virtuais Python.

#### Pronto para Começar!

Caso haja alguma dúvida durante a instalação, você também pode conferir o artigo completo da Asimov Academy: [Como Instalar Python: Um Guia Completo para Iniciantes](https://hub.asimov.academy/tutorial/como-instalar-python-um-guia-completo-para-iniciantes/).

Com o Python instalado, você já pode seguir para a instalação da sua IDE e começar a aprender a escrever seus primeiros scripts. Bons estudos!

---

← [Setup inicial do Cursor e rodando nosso primeiro script](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a02-setup-inicial-do-cursor-e-rodando-nosso-primeiro.md) · [Guia de Instalação – Cursor](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a04-guia-de-instalacao-cursor.md) →
